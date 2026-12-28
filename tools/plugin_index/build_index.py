"""Build the plugin index: ``plugin-index/entries/*.toml`` in, ``index.json`` (and its signature) out.

``.github/workflows/plugin-index.yml`` runs this through ``publish-gh-pages.sh`` beside it, which publishes the
result on ``gh-pages`` under ``plugins/`` (``plugin-index/README.md`` says how entries are added and reviewed).
Run by hand from the repository root::

    pip install .                       # Navigator's metadata: its requirements, the wheel reader
    python tools/plugin_index/build_index.py --entries plugin-index/entries --out build/plugin-index \
        [--previous build/plugin-index/index.json] [--sign KEYID]

An entry is one reviewed plugin, merged by a maintainer::

    # plugin-index/entries/git.toml -- the file's name is the plugin's id
    source = "pypi:navigator-plugin-git"        # or "github:owner/repo" (its releases' .whl assets)
    maintainers = ["Ann Author <ann@example.org>"]
    homepage = "https://github.com/ann/navigator-plugin-git"    # else the manifest's
    reviewed = "1.2.0"                          # the newest release a maintainer has read; later ones wait

For each release of each entry up to ``reviewed`` (all, with ``reviewed =
"*"``) the wheel is fetched and checked -- its ``plugin.toml`` names the
entry's id and the release's version, the generated ``*_nml.py`` of every
``.nml`` is there and current (``navml build --check``), it does not
require Navigator itself -- and its dependencies are locked: for each Python
version and machine, the exact wheels (address and sha256) pip would install
beside Navigator's own requirements, found with ``pip install --dry-run
--report``.  A release already in ``--previous`` with the same wheel and
sha256 is taken from it as it was: nightly runs fetch only what is new.

A release that fails a check is left out and said in ``report.txt`` beside the index;
the rest of the index is built.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import urllib.request
import zipfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Protocol

from navigator.lib.plugins import manifest as manifests
from navigator.lib.plugins.wheel import WheelError, canonical, open_wheel

#: The index schema written (``navigator.lib.plugins.index.SCHEMA``).
SCHEMA = 1
#: The Pythons locked for: those Navigator supports.
PYTHONS = ("3.12", "3.13", "3.14")
#: The machines locked for, and the pip platform tags each takes.
PLATFORMS = {
    "linux_x86_64": ("manylinux_2_28_x86_64", "manylinux_2_17_x86_64", "manylinux2014_x86_64", "linux_x86_64"),
    "linux_aarch64": ("manylinux_2_28_aarch64", "manylinux_2_17_aarch64", "manylinux2014_aarch64", "linux_aarch64"),
}
#: Navigator's own distributions: a plugin must not require them.
NAVIGATOR = {"navigator-fm", "navfm"}


@dataclass
class Found:
    """One release of a plugin where its source keeps it."""

    version: str
    url: str
    sha256: str = ""
    size: int = 0


class Sources(Protocol):
    """Where a plugin's releases are found and fetched from; :class:`Web` is the real one."""

    def releases(self, source: str) -> list[Found]:
        """Every release of *source* (``pypi:NAME``, ``github:OWNER/REPO`` or ``repo:PATH``)."""

    def download(self, url: str, target: Path) -> None:
        """Fetch *url* into the file *target*."""


class Locker(Protocol):
    """What works out a wheel's dependencies; :class:`Pip` is the real one."""

    def lock(self, wheel: Path, python: str, platform: str) -> list[dict[str, str]] | None:
        """The locked dependencies of *wheel* for *python* on *platform*, or None when they cannot
        be installed."""


# -- where releases are ----------------------------------------------------------------------------------


def _get_json(url: str) -> Any:
    headers = {"User-Agent": "navigator-plugin-index", "Accept": "application/json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as response:
        return json.load(response)


#: Where ``repo:`` plugins' wheels are, relative to ``index.json``: the client
#: resolves it against the address it read the index from, so the index works
#: wherever it is served -- navigatorfm.org, GitHub Pages, a mirror on disk.
WHEEL_BASE = "wheels/"


def source_digest(package: Path) -> str:
    """A digest of a plugin package's files (names and contents, ``__pycache__``
    left out): what tells a ``repo:`` plugin's code changed under one version."""
    digest = hashlib.sha256()
    for path in sorted(package.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            digest.update(str(path.relative_to(package)).encode() + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()


class Web:
    """PyPI's JSON API, GitHub's releases, and ``repo:PATH`` -- a plugin kept in
    this repository (``plugins/git``), whose wheel is built here.

    A ``repo:`` plugin has one release, the version its ``plugin.toml`` says.  Its
    wheel goes to *wheels* (the published ``plugins/wheels/``, restored before the
    build) and is named by :data:`WHEEL_BASE`, relative to the index.  **A version's wheel is built
    once**: one already in *wheels* is used as it is, so its sha256 never changes
    under the index's pin.  Beside each, ``NAME.whl.source`` keeps the digest of the
    package it was built from; code changed without the version raised is said in
    the report (:attr:`notes`), and the old wheel stays what is published."""

    def __init__(self, *, root: Path = Path("."), wheels: Path | None = None, base: str = WHEEL_BASE) -> None:
        self.root = root
        self.wheels = wheels
        self.base = base
        #: Lines for the report, about ``repo:`` plugins.
        self.notes: list[str] = []
        #: A ``repo:`` wheel's file, by its address.
        self._local: dict[str, Path] = {}

    def _repo_release(self, relative: str) -> list[Found]:
        project = (self.root / relative).resolve()
        packages = [path.parent for path in project.glob("*/plugin.toml")]
        if len(packages) != 1:
            raise ValueError(f"repo:{relative} holds no single plugin package")
        manifest = manifests.read(packages[0] / "plugin.toml")
        if self.wheels is None:
            raise ValueError(f"repo:{relative}: no wheels directory to build into (--wheels)")
        meta = tomllib.loads((project / "pyproject.toml").read_text(encoding="utf-8")).get("project", {})
        if str(meta.get("version", "")) != manifest.version:
            raise ValueError(f"repo:{relative}: pyproject.toml's version {meta.get('version')} is not "
                             f"plugin.toml's {manifest.version}")
        self.wheels.mkdir(parents=True, exist_ok=True)
        # The file name a wheel of this distribution and version has (PEP 427: - . folded to _).
        name = f"{re.sub(r'[-_.]+', '_', str(meta.get('name', ''))).lower()}-{manifest.version}-py3-none-any.whl"
        wheel = self.wheels / name
        digest = source_digest(packages[0])
        stamp = wheel.with_name(wheel.name + ".source")
        if wheel.is_file():
            if stamp.is_file() and stamp.read_text().strip() != digest:
                self.notes.append(f"{manifest.id} {manifest.version}: its code changed but its version did not; "
                                  f"the wheel published for {manifest.version} stays -- raise the version")
        else:
            with tempfile.TemporaryDirectory() as out:
                done = subprocess.run([sys.executable, "-m", "build", "--wheel", "--outdir", out, str(project)],
                                      capture_output=True, text=True)
                built = list(Path(out).glob("*.whl"))
                if done.returncode != 0 or len(built) != 1:
                    said = (done.stderr or done.stdout).strip().splitlines()
                    raise ValueError(f"repo:{relative}: building the wheel failed: {said[-1] if said else 'no output'}")
                if built[0].name != name:
                    raise ValueError(f"repo:{relative}: the build made {built[0].name}, not {name}")
                shutil.move(str(built[0]), wheel)
            stamp.write_text(digest + "\n")
        url = self.base + name
        self._local[url] = wheel
        return [Found(manifest.version, url, sha256_of(wheel), wheel.stat().st_size)]

    def releases(self, source: str) -> list[Found]:
        """The wheels of *source*: built from this repository for ``repo:``, a PyPI project's
        releases for ``pypi:``, a GitHub repository's published releases for ``github:``."""
        kind, _, name = source.partition(":")
        if kind == "repo":
            return self._repo_release(name)
        if kind == "pypi":
            data = _get_json(f"https://pypi.org/pypi/{name}/json")
            found = []
            for version, files in data.get("releases", {}).items():
                for file in files:
                    if file.get("packagetype") == "bdist_wheel" and not file.get("yanked"):
                        found.append(Found(version, file["url"], file["digests"]["sha256"], file.get("size", 0)))
            return found
        if kind == "github":
            found = []
            for release in _get_json(f"https://api.github.com/repos/{name}/releases"):
                if release.get("draft") or release.get("prerelease"):
                    continue
                for asset in release.get("assets", []):
                    if asset["name"].endswith(".whl"):
                        digest = str(asset.get("digest") or "")
                        found.append(Found(release["tag_name"].lstrip("v"), asset["browser_download_url"],
                                           digest.removeprefix("sha256:"), asset.get("size", 0)))
            return found
        raise ValueError(f"source {source!r} is not pypi:NAME, github:OWNER/REPO or repo:PATH")

    def download(self, url: str, target: Path) -> None:
        """Fetch *url* into *target*, copying a wheel built here instead of downloading it."""
        if url in self._local:
            shutil.copyfile(self._local[url], target)
            return
        request = urllib.request.Request(url, headers={"User-Agent": "navigator-plugin-index"})
        with urllib.request.urlopen(request, timeout=120) as response, target.open("wb") as file:
            while block := response.read(1 << 16):
                file.write(block)


# -- locking dependencies --------------------------------------------------------------------------------


def navigator_requirements() -> list[str]:
    """Navigator's own requirements, as the installed ``navigator-fm`` states them."""
    import importlib.metadata

    try:
        return [each.split(";")[0].strip() for each in importlib.metadata.requires("navigator-fm") or []
                if "extra ==" not in each]
    except importlib.metadata.PackageNotFoundError:
        return []


class Pip:
    """Locks with ``pip install --dry-run --report``: what pip would install for
    *python* on *platform*, beside Navigator's own requirements (as constraints,
    so a dependency never needs another version of one of them)."""

    def __init__(self, requirements: list[str] | None = None) -> None:
        self.requirements = navigator_requirements() if requirements is None else requirements
        self.own = {canonical(re.split(r"[<>=!~\[ ]", each, maxsplit=1)[0]) for each in self.requirements}

    def lock(self, wheel: Path, python: str, platform: str) -> list[dict[str, str]] | None:
        """What pip would install beside the wheel (each name, version, URL and SHA-256), leaving
        out the plugin and Navigator's own requirements; None when pip finds no way."""
        with tempfile.TemporaryDirectory() as work:
            constraints = Path(work) / "constraints.txt"
            constraints.write_text("\n".join(self.requirements) + "\n")
            report = Path(work) / "report.json"
            command = [sys.executable, "-m", "pip", "install", "--dry-run", "--ignore-installed", "--quiet",
                       "--only-binary=:all:", "--python-version", python, "--implementation", "cp",
                       "--target", str(Path(work) / "target"), "--report", str(report), "-c", str(constraints)]
            for tag in PLATFORMS[platform]:
                command += ["--platform", tag]
            done = subprocess.run([*command, str(wheel)], capture_output=True, text=True)
            if done.returncode != 0:
                return None
            installs = json.loads(report.read_text())["install"]
        locked = []
        for item in installs:
            name = canonical(item["metadata"]["name"])
            info = item.get("download_info", {})
            url = info.get("url", "")
            if url.startswith("file:") or name in self.own:
                continue  # the plugin itself; Navigator's own, there already
            hashes = info.get("archive_info", {}).get("hashes", {})
            sha256 = hashes.get("sha256") or info.get("archive_info", {}).get("hash", "").removeprefix("sha256=")
            locked.append({"name": item["metadata"]["name"], "version": item["metadata"]["version"],
                           "url": url, "sha256": sha256})
        return sorted(locked, key=lambda each: canonical(each["name"]))


def collapse(locks: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Per Python, one ``any`` lock when every machine's is the same list of
    pure-Python wheels -- the common case -- else each machine's."""
    result = []
    for python in sorted({lock["python"] for lock in locks}):
        mine = [lock for lock in locks if lock["python"] == python]
        lists = [json.dumps(lock["dependencies"], sort_keys=True) for lock in mine]
        pure = all(each["url"].endswith("-none-any.whl") for lock in mine for each in lock["dependencies"])
        if len(set(lists)) == 1 and pure:
            result.append({"python": python, "platform": "any", "dependencies": mine[0]["dependencies"]})
        else:
            result += mine
    return result


# -- checking a release ----------------------------------------------------------------------------------


class Rejected(Exception):
    """A release left out of the index: why."""


def sha256_of(path: Path) -> str:
    """The SHA-256 of the file at *path*, in hex."""
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def check_markup(wheel: Path) -> None:
    """Every ``.nml`` of the wheel with its generated half, current:
    ``navml build --check`` on the unpacked package (it compiles markup and
    compares; nothing of the plugin is run)."""
    with zipfile.ZipFile(wheel) as archive:
        if not any(name.endswith(".nml") for name in archive.namelist()):
            return
        with tempfile.TemporaryDirectory() as work:
            archive.extractall(work)
            packages = sorted({name.split("/")[0] for name in archive.namelist() if name.endswith(".nml")})
            done = subprocess.run([sys.executable, "-m", "navml", "build", "--check", *packages], cwd=work,
                                  capture_output=True, text=True, env={**os.environ, "PYTHONPATH": work})
            if done.returncode != 0:
                said = (done.stdout + done.stderr).strip().splitlines()
                raise Rejected("its generated markup is missing or stale (navml build --check)"
                               + (f": {said[-1]}" if said else ""))


def examine(plugin_id: str, found: Found, path: Path) -> manifests.Manifest:
    """*path*, a release's wheel, checked; its manifest.  :class:`Rejected` when not fit."""
    try:
        wheel = open_wheel(path)
    except WheelError as error:
        raise Rejected(str(error)) from error
    if found.sha256 and found.sha256 != wheel.sha256:
        raise Rejected("its sha256 is not the one its source states")
    if len(wheel.plugin_packages) != 1:
        raise Rejected("it has no single package with a plugin.toml")
    try:
        manifest = manifests.parse(wheel.manifest_text(wheel.plugin_packages[0]), path)
    except manifests.ManifestError as error:
        raise Rejected(str(error)) from error
    if manifest.id != plugin_id:
        raise Rejected(f"its plugin.toml's id is {manifest.id}, the entry's is {plugin_id}")
    if manifests._release(manifest.version) != manifests._release(found.version):
        raise Rejected(f"its plugin.toml's version is {manifest.version}, the release is {found.version}")
    if any(requirement.name in NAVIGATOR for requirement in wheel.requires):
        raise Rejected("it requires Navigator itself; a plugin runs inside Navigator and must not")
    check_markup(path)
    return manifest


# -- the build -------------------------------------------------------------------------------------------


def _reviewed(found: Found, reviewed: str) -> bool:
    if reviewed == "*":
        return True
    try:
        return manifests._release(found.version) <= manifests._release(reviewed)
    except ValueError:
        return False


def build(entries: Path, *, sources: Sources, locker: Locker, previous: dict[str, Any] | None = None,
          pythons: Iterable[str] = PYTHONS, platforms: Iterable[str] = tuple(PLATFORMS),
          report: list[str] | None = None) -> dict[str, Any]:
    """The index from the entries in *entries*, as a dict ready for ``json.dump``."""
    report = [] if report is None else report
    old = {plugin_id: {(release["wheel"]["url"], release["wheel"]["sha256"]): release
                       for release in data.get("versions", [])}
           for plugin_id, data in (previous or {}).get("plugins", {}).items()}
    plugins: dict[str, Any] = {}
    for file in sorted(entries.glob("*.toml")):
        plugin_id = file.stem
        try:
            entry = tomllib.loads(file.read_text(encoding="utf-8"))
            if not manifests.ID.match(plugin_id):
                raise Rejected(f"{plugin_id} is not an id (lower-case letters and digits)")
            releases = sources.releases(entry["source"])
        except (Rejected, KeyError, ValueError, OSError, tomllib.TOMLDecodeError) as error:
            report.append(f"{plugin_id}: left out: {error}")
            continue
        reviewed = str(entry.get("reviewed", ""))
        versions, newest = [], None
        for found in sorted(releases, key=lambda each: manifests._release(each.version) if
                            re.match(r"\d", each.version) else (), reverse=True):
            if not _reviewed(found, reviewed):
                report.append(f"{plugin_id} {found.version}: waits for review (reviewed = {reviewed!r})")
                continue
            kept = old.get(plugin_id, {}).get((found.url, found.sha256)) if found.sha256 else None
            if kept is not None:
                versions.append(kept)
                continue
            with tempfile.TemporaryDirectory() as work:
                path = Path(work) / found.url.rsplit("/", 1)[-1]
                try:
                    sources.download(found.url, path)
                    manifest = examine(plugin_id, found, path)
                except (Rejected, OSError) as error:
                    report.append(f"{plugin_id} {found.version}: left out: {error}")
                    continue
                locks = []
                for python in pythons:
                    for platform in platforms:
                        locked = locker.lock(path, python, platform)
                        if locked is None:
                            report.append(f"{plugin_id} {found.version}: no lock for Python {python} {platform}")
                        else:
                            locks.append({"python": python, "platform": platform, "dependencies": locked})
                if not locks:
                    report.append(f"{plugin_id} {found.version}: left out: no Python and machine it installs on")
                    continue
                versions.append({"version": manifest.version, "api": manifest.api, "navigator": manifest.navigator,
                                 "wheel": {"url": found.url, "sha256": sha256_of(path), "size": path.stat().st_size},
                                 "locks": collapse(locks),
                                 **({"platforms": list(manifest.platforms)} if manifest.platforms else {})})
                newest = newest or manifest
        if not versions:
            report.append(f"{plugin_id}: left out: no release passed")
            continue
        # What the newest release fetched says of itself; else what the index said before.
        if newest is not None:
            about = {"name": newest.name, "description": newest.description, "homepage": newest.homepage,
                     "license": newest.license, "category": newest.category, "tags": list(newest.tags)}
        else:
            before = (previous or {}).get("plugins", {}).get(plugin_id, {})
            about = {key: before.get(key, "") for key in ("name", "description", "homepage", "license", "category")}
            about["tags"] = list(before.get("tags", []))
        plugins[plugin_id] = {**about, "name": about["name"] or plugin_id,
                              "homepage": entry.get("homepage") or about["homepage"],
                              "maintainers": list(entry.get("maintainers", [])), "versions": versions}
    return {"schema": SCHEMA, "generated": datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "plugins": plugins}


def sign(path: Path, key: str) -> Path:
    """``PATH.asc``, an armoured detached signature by *key* (a signing
    subkey's long id, as the release workflow's ``GPG_KEY_ID`` is)."""
    signature = path.with_name(path.name + ".asc")
    subprocess.run(["gpg", "--batch", "--yes", "--armor", "--detach-sign", "--local-user", key, "--output",
                    str(signature), str(path)], check=True)
    return signature


def main(argv: list[str] | None = None) -> int:
    """Build ``index.json`` and ``report.txt`` into ``--out`` from the entries, signing the index
    when given a key."""
    parser = argparse.ArgumentParser(description="Build the plugin index from entries/*.toml.")
    parser.add_argument("--entries", type=Path, default=Path("plugin-index/entries"))
    parser.add_argument("--out", type=Path, default=Path("build/plugin-index"))
    parser.add_argument("--previous", default=None,
                        help="the index published before (a path or an https:// address): releases in it are reused")
    parser.add_argument("--sign", metavar="KEYID", default=os.environ.get("GPG_KEY_ID") or None,
                        help="sign index.json with this key (default: $GPG_KEY_ID, the release's signing subkey)")
    parser.add_argument("--python", action="append", default=None, help=f"default: {', '.join(PYTHONS)}")
    parser.add_argument("--platform", action="append", default=None, choices=sorted(PLATFORMS))
    parser.add_argument("--wheels", type=Path, default=None,
                        help="where repo: plugins' wheels are kept and built (default: OUT/wheels)")
    parser.add_argument("--wheel-base", default=WHEEL_BASE, help=f"the address they are served from (default: {WHEEL_BASE})")
    args = parser.parse_args(argv)
    previous = None
    if args.previous:
        try:
            previous = (_get_json(args.previous) if "://" in args.previous
                        else json.loads(Path(args.previous).read_text()))
        except (OSError, ValueError) as error:
            print(f"build_index: --previous {args.previous}: {error}; building from nothing", file=sys.stderr)
    report: list[str] = []
    sources = Web(wheels=args.wheels or args.out / "wheels", base=args.wheel_base)
    index = build(args.entries, sources=sources, locker=Pip(), previous=previous,
                  pythons=args.python or PYTHONS, platforms=args.platform or tuple(PLATFORMS), report=report)
    report += sources.notes
    args.out.mkdir(parents=True, exist_ok=True)
    target = args.out / "index.json"
    target.write_text(json.dumps(index, indent=1, sort_keys=True) + "\n")
    (args.out / "report.txt").write_text("\n".join(report) + ("\n" if report else ""))
    if args.sign:
        sign(target, args.sign)
    print(f"{len(index['plugins'])} plugins in {target}; {len(report)} lines in report.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
