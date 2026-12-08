"""Unpacking a wheel into a plugin's directory, with the standard library alone.

Navigator installs plugins itself rather than through pip: under the ``.deb``
there is often no pip at all, and a system Python refuses ``pip install``
(PEP 668).  A wheel is a zip with a fixed layout (PEP 427, PEP 491), so
unpacking one is small:

* its name says which Pythons and platforms it is for (:func:`fits`);
* ``*.dist-info/WHEEL`` says it is a wheel of version 1;
* ``*.dist-info/RECORD`` lists every file with its sha256, and every file
  is checked against it -- one missing from it, or not matching, refuses the
  wheel;
* a name that would land outside the target (absolute, ``..``) refuses it;
* ``*.data/purelib`` and ``platlib`` go into the target with the rest;
  ``scripts``, ``headers`` and ``data`` are left out (a plugin runs inside
  Navigator, nothing of it on ``PATH``), and said.

What a wheel needs (``Requires-Dist``) is read here and checked by
:mod:`navigator.lib.plugins.store`.
"""

from __future__ import annotations

import base64
import csv
import hashlib
import io
import re
import sys
import sysconfig
import zipfile
from dataclasses import dataclass, field
from email.parser import HeaderParser
from pathlib import Path, PurePosixPath

__all__ = ["Requirement", "Wheel", "WheelError", "canonical", "fits", "open_wheel", "sha256_of"]

#: The most a wheel may unpack to: a plugin is not a data set.
MAX_SIZE = 512 * 1024 * 1024
#: ``name-version(-build)?-python-abi-platform.whl``.
NAME = re.compile(r"(?P<name>[^-]+)-(?P<version>[^-]+)(-(?P<build>\d[^-]*))?-(?P<python>[^-]+)-(?P<abi>[^-]+)"
                  r"-(?P<platform>[^-]+)\.whl\Z")


class WheelError(ValueError):
    """A wheel that cannot be installed: why, in one line."""


def canonical(name: str) -> str:
    """A distribution's name as PEP 503 compares it: ``Foo_Bar`` is ``foo-bar``."""
    return re.sub(r"[-_.]+", "-", name).lower()


def sha256_of(path: Path) -> str:
    """The SHA-256 of the file at *path*, in hexadecimal."""
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


@dataclass(frozen=True)
class Requirement:
    """One ``Requires-Dist``: the name, its version range as written, and its
    environment marker (``python_version < "3.13"``), empty when none."""

    name: str
    spec: str = ""
    marker: str = ""

    @classmethod
    def parse(cls, text: str) -> Requirement:
        """*text*, a ``Requires-Dist`` value, read; :class:`WheelError` when it cannot be."""
        text, _, marker = text.partition(";")
        found = re.match(r"\s*([A-Za-z0-9][A-Za-z0-9._-]*)\s*(\[[^\]]*\])?\s*\(?([^)]*)\)?\s*\Z", text)
        if found is None:
            raise WheelError(f"Requires-Dist {text.strip()!r} cannot be read")
        return cls(canonical(found.group(1)), found.group(3).strip(), marker.strip())

    @property
    def extra_only(self) -> bool:
        """Wanted only for an *extra* (``extra == "docs"``): never by a plugin."""
        return bool(re.search(r"\bextra\b", self.marker))


@dataclass
class Wheel:
    """A wheel file, read but not unpacked."""

    path: Path
    name: str
    version: str
    tags: tuple[str, str, str]
    requires: list[Requirement] = field(default_factory=list)
    #: The top-level directories holding a ``plugin.toml``: a plugin's package.
    plugin_packages: list[str] = field(default_factory=list)
    #: The members, in the order of the zip, each a ``(name, where it goes)``.
    members: list[tuple[str, str]] = field(default_factory=list)
    #: What will not be installed, said to the user.
    notes: list[str] = field(default_factory=list)
    sha256: str = ""
    #: ``name-version.dist-info``, as the file's name spells them.
    dist_info: str = ""

    @property
    def key(self) -> str:
        """The distribution's name as PEP 503 compares it."""
        return canonical(self.name)

    def manifest_text(self, package: str) -> str:
        """The text of *package*'s ``plugin.toml`` in the wheel; :class:`WheelError` when it has none."""
        with zipfile.ZipFile(self.path) as archive:
            for name, target in self.members:
                if target == f"{package}/plugin.toml":
                    return archive.read(name).decode("utf-8")
        raise WheelError(f"{self.path.name}: no {package}/plugin.toml")

    def unpack(self, target: Path) -> list[str]:
        """Every member into *target* (which must not exist yet), checked
        against ``RECORD`` as it goes; the files written, relative to it."""
        target.mkdir(parents=True)
        written = []
        with zipfile.ZipFile(self.path) as archive:
            hashes = _record(archive, self.dist_info)
            for name, where in self.members:
                data = archive.read(name)
                expected = hashes.get(name)
                if expected is not None and expected != _digest(data):
                    raise WheelError(f"{self.path.name}: {name} does not match its RECORD hash")
                destination = target / where
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(data)
                written.append(where)
        return written


def _digest(data: bytes) -> str:
    return "sha256=" + base64.urlsafe_b64encode(hashlib.sha256(data).digest()).rstrip(b"=").decode("ascii")


def _record(archive: zipfile.ZipFile, dist_info: str) -> dict[str, str | None]:
    """``RECORD``: each member's hash, None for those listed without one
    (``RECORD`` itself, signatures)."""
    try:
        text = archive.read(f"{dist_info}/RECORD").decode("utf-8")
    except KeyError as error:
        raise WheelError(f"no {dist_info}/RECORD") from error
    hashes: dict[str, str | None] = {}
    for row in csv.reader(io.StringIO(text)):
        if not row:
            continue
        digest = row[1] if len(row) > 1 else ""
        if digest and not digest.startswith("sha256="):
            raise WheelError(f"RECORD: {row[0]} is hashed with {digest.partition('=')[0]}, not sha256")
        hashes[row[0]] = digest or None
    return hashes


def _safe(name: str) -> str:
    path = PurePosixPath(name)
    if name.startswith("/") or "\\" in name or ".." in path.parts or not path.parts:
        raise WheelError(f"{name!r} would be written outside the plugin's directory")
    return str(path)


def open_wheel(path: Path) -> Wheel:
    """*path*, read and checked: its name, ``WHEEL``, ``METADATA``, ``RECORD``
    and where each member goes.  Nothing is written."""
    found = NAME.match(path.name)
    if found is None:
        raise WheelError(f"{path.name} is not named as a wheel is")
    if not zipfile.is_zipfile(path):
        raise WheelError(f"{path.name} is not a zip file")
    with zipfile.ZipFile(path) as archive:
        infos = archive.infolist()
        dist_info = f"{found['name']}-{found['version']}.dist-info"
        names = {info.filename for info in infos}
        if f"{dist_info}/WHEEL" not in names:
            raise WheelError(f"{path.name}: no {dist_info}/WHEEL")
        headers = HeaderParser().parsestr(archive.read(f"{dist_info}/WHEEL").decode("utf-8"))
        if not str(headers.get("Wheel-Version", "")).startswith("1."):
            raise WheelError(f"{path.name}: Wheel-Version {headers.get('Wheel-Version')} is not 1.x")
        metadata = HeaderParser().parsestr(archive.read(f"{dist_info}/METADATA").decode("utf-8")) \
            if f"{dist_info}/METADATA" in names else None
        hashes = _record(archive, dist_info)
        if sum(info.file_size for info in infos) > MAX_SIZE:
            raise WheelError(f"{path.name} unpacks to more than {MAX_SIZE >> 20} MB")
        wheel = Wheel(path, found["name"], found["version"], (found["python"], found["abi"], found["platform"]),
                      dist_info=dist_info)
        data = f"{found['name']}-{found['version']}.data/"
        for info in infos:
            name = info.filename
            if name.endswith("/"):
                continue
            _safe(name)
            if name not in hashes:
                raise WheelError(f"{path.name}: {name} is not in RECORD")
            if name.startswith(data):
                kind, _, rest = name[len(data):].partition("/")
                if kind in ("purelib", "platlib") and rest:
                    wheel.members.append((name, _safe(rest)))
                else:
                    wheel.notes.append(f"{path.name}: {kind} file {rest} is not installed")
                continue
            wheel.members.append((name, name))
        if metadata is not None:
            wheel.requires = [Requirement.parse(text) for text in metadata.get_all("Requires-Dist") or []]
        wheel.plugin_packages = sorted({target.split("/")[0] for _, target in wheel.members
                                        if target.count("/") == 1 and target.endswith("/plugin.toml")})
    wheel.sha256 = sha256_of(path)
    return wheel


# -- which Pythons and platforms ----------------------------------------------------------------------


def _platforms() -> set[str]:
    """This machine's platform tags: ``any``, and for Linux each
    ``manylinux``/``musllinux``/``linux`` of its architecture."""
    machine = sysconfig.get_platform().replace("-", "_").replace(".", "_")
    tags = {"any", machine}
    if machine.startswith("linux_"):
        arch = machine.removeprefix("linux_")
        tags.add(f"linux_{arch}")
        tags.update({f"manylinux{suffix}_{arch}" for suffix in ("1", "2010", "2014")})
    return tags


def fits(wheel: Wheel, version: tuple[int, int] | None = None) -> str:
    """Why *wheel* cannot run on this Python and platform, or ``""``.  Its
    tags may be compressed (``py2.py3``); a ``manylinux_2_X`` one is taken
    for any glibc Linux of its architecture."""
    major, minor = version or sys.version_info[:2]
    pythons, abis, platforms = (part.split(".") for part in wheel.tags)
    here = f"cp{major}{minor}"

    def python_ok(tag: str) -> bool:
        if tag in (f"py{major}", f"py{major}{minor}", here):
            return True
        found = re.fullmatch(r"(?:py|cp)(\d)(\d+)", tag)
        # An older one is fine for pure Python, and for cpXY with abi3 (the ABI tag decides).
        return found is not None and int(found[1]) == major and int(found[2]) <= minor

    def abi_ok(tag: str) -> bool:
        return tag in ("none", "abi3", here, here + "m")

    def platform_ok(tag: str) -> bool:
        if tag in _platforms():
            return True
        found = re.fullmatch(r"(manylinux|musllinux)_\d+_\d+_(\w+)", tag)
        machine = sysconfig.get_platform().replace("-", "_")
        return found is not None and machine.startswith("linux") and machine.endswith(found[2])

    if not any(python_ok(tag) for tag in pythons):
        return f"{wheel.path.name} is for {'.'.join(pythons)}, not Python {major}.{minor}"
    if not any(abi_ok(tag) for tag in abis):
        return f"{wheel.path.name} is built for {'.'.join(abis)}"
    if not any(platform_ok(tag) for tag in platforms):
        return f"{wheel.path.name} is for {'.'.join(platforms)}, not {sysconfig.get_platform()}"
    return ""
