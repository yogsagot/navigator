"""*Transform pictures*: each picture turned upright by its EXIF orientation,
made smaller, stripped of its metadata and saved in another format -- on a
thread, a picture at a time.

A picture is written to a temporary file beside its target and moved over it
only once whole, so a failure (or a stop) leaves no half-written picture.
Before the first is written, the ``file.write`` hook is asked about every
target at once (``hooks.asker``): a plugin may refuse them all.  Converting
to another format writes a new file under the new extension and leaves the
original where it was.
"""

from __future__ import annotations

import os
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from navigator.lib.system.job import Job, Stopped

#: Each format offered, and the extension its files get.
FORMATS = {"JPEG": ".jpg", "PNG": ".png", "WEBP": ".webp", "TIFF": ".tif"}
#: The origin the ``file.write`` hook is told.
ORIGIN = "plugin_photos"


@dataclass
class Plan:
    """What to do to each picture."""

    upright: bool = True
    longest: int = 0
    strip: bool = False
    format: str = ""
    quality: int = 95
    replace: bool = True
    suffix: str = "_edited"
    keep_times: bool = True


class TransformJob(Job):
    """The worker's progress: how many of how many, and which."""

    def __init__(self) -> None:
        super().__init__()
        self.count = 0
        self.total = 0
        self.current = ""
        self.written: list[Path] = []
        self.failed: list[tuple[Path, str]] = []


def target_of(path: Path, plan: Plan) -> Path:
    """Where *path*'s new picture goes."""
    extension = FORMATS.get(plan.format, path.suffix) if plan.format else path.suffix
    if plan.format and extension.lower() in (".jpg", ".jpeg") and path.suffix.lower() in (".jpg", ".jpeg", ".jpe"):
        extension = path.suffix  # a JPEG stays .jpeg if it was
    stem = path.stem if plan.replace else path.stem + plan.suffix
    return path.with_name(stem + extension)


def transform_one(path: Path, target: Path, plan: Plan) -> None:
    """*path*'s picture, transformed by *plan*, written to *target* whole or not at all."""
    from PIL import Image, ImageOps

    info = path.stat()
    with Image.open(path) as opened:
        opened.load()
        source_format = opened.format or ""
        image = ImageOps.exif_transpose(opened) if plan.upright else opened.copy()
        icc = opened.info.get("icc_profile")
    if plan.longest > 0 and max(image.size) > plan.longest:
        image.thumbnail((plan.longest, plan.longest), Image.Resampling.LANCZOS)
    kind = plan.format or source_format or "PNG"
    options: dict[str, Any] = {}
    if not plan.strip:
        exif = image.getexif()
        if exif:
            options["exif"] = exif.tobytes()
        if icc:
            options["icc_profile"] = icc
    if kind in ("JPEG", "WEBP"):
        options["quality"] = max(1, min(plan.quality, 100))
    if kind == "JPEG" and image.mode not in ("RGB", "L", "CMYK"):
        image = image.convert("RGB")
    handle, temporary = tempfile.mkstemp(prefix=".photos-", suffix=target.suffix, dir=target.parent)
    os.close(handle)
    try:
        image.save(temporary, format=kind, **options)
        os.chmod(temporary, info.st_mode & 0o7777)
        if plan.keep_times:
            os.utime(temporary, ns=(info.st_atime_ns, info.st_mtime_ns))
        os.replace(temporary, target)
    except BaseException:
        try:
            os.unlink(temporary)
        except OSError:
            pass
        raise


def run(paths: list[Path], plan: Plan, job: TransformJob, ask: Any = None) -> list[Path]:
    """Every picture of *paths* transformed; the files written.  *ask*
    (``hooks.asker``'s) is asked about every target first, and raises
    ``WriteRefused`` when a plugin says no.  A picture that fails is noted in
    ``job.failed`` and the rest go on."""
    targets = [target_of(path, plan) for path in paths]
    if ask is not None:
        ask(targets, [target.exists() for target in targets])
    job.total = len(paths)
    for path, target in zip(paths, targets):
        job.wait_while_paused()
        if job.stopped:
            raise Stopped
        job.current = path.name
        try:
            transform_one(path, target, plan)
        except Stopped:
            raise
        except Exception as error:  # Pillow's many kinds, and OSError
            job.failed.append((path, str(error) or type(error).__name__))
        else:
            job.written.append(target)
        job.count += 1
    return job.written
