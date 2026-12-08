"""Which installed package owns a file, and what each package installed.

Three package databases are read, whichever this system has:

* **dpkg** (Debian, Ubuntu): ``/var/lib/dpkg/info/PACKAGE.list`` -- every
  path a package installed -- read once into an index by directory, kept
  until ``/var/lib/dpkg/status`` changes.  ``/var/lib/dpkg/diversions`` moves
  a diverted file to the package that diverted it.  A path is looked up by
  its directory's real path, so ``/bin/ls`` -- listed by its package while the
  file is ``/usr/bin/ls`` on a merged ``/usr`` -- is found;
* **pacman** (Arch): ``/var/lib/pacman/local/*/files`` and ``desc``, the same way;
* **rpm** (Fedora, openSUSE): ``rpm -qf`` for a directory's names at once
  (its database needs librpm), kept per directory until it changes.

Everything here blocks: the panel's scan thread or a drive's.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import threading
from dataclasses import dataclass, field
from pathlib import Path

DPKG_INFO = Path("/var/lib/dpkg/info")
DPKG_STATUS = Path("/var/lib/dpkg/status")
DPKG_DIVERSIONS = Path("/var/lib/dpkg/diversions")
PACMAN_LOCAL = Path("/var/lib/pacman/local")

#: A path owned by several packages (a directory they share): no one owner.
SHARED = ""


@dataclass
class Package:
    """One installed package: its name, version, installed size (bytes, 0 unknown) and when (0 unknown)."""

    name: str
    version: str = ""
    size: int = 0
    when: float = 0.0


class Index:
    """A package database read: owners by directory and name, each package's paths."""

    kind = ""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._stamp: float | None = None
        #: real directory -> name -> owning package (or :data:`SHARED`).
        self.owners_by_dir: dict[str, dict[str, str]] = {}
        self.packages: dict[str, Package] = {}

    def stamp(self) -> float:
        return 0.0

    def build(self) -> None:
        raise NotImplementedError

    def fresh(self) -> None:
        """Read again when the database changed since; first read when never read.  What was read before
        stays to be looked at meanwhile: the new reading replaces it whole."""
        import copy

        with self._lock:
            stamp = self.stamp()
            if self._stamp == stamp:
                return
            reading = copy.copy(self)
            reading.owners_by_dir, reading.packages = {}, {}
            reading.build()
            self.owners_by_dir, self.packages = reading.owners_by_dir, reading.packages
            self._stamp = stamp

    @property
    def read(self) -> bool:
        """Whether the database has been read at all."""
        return self._stamp is not None

    @property
    def current(self) -> bool:
        """Whether what was read is the database as it is now."""
        return self._stamp is not None and self._stamp == self.stamp()

    def owner(self, real_directory: str, name: str) -> str:
        """The package owning *name* in *real_directory* (a real path), as last read; "" for none."""
        return self.owners_by_dir.get(real_directory, {}).get(name) or ""

    def owners(self, directory: Path, names: list[str]) -> dict[str, str]:
        """The owning package of each of *names* in *directory* that one package owns."""
        self.fresh()
        known = self.owners_by_dir.get(os.path.realpath(directory), {})
        return {name: known[name] for name in names if known.get(name)}

    def files(self, package: str) -> list[str]:
        """Every path *package* installed, as its database lists them."""
        raise NotImplementedError

    # -- shared by the indexes that read file lists -------------------------------------------

    def _add(self, path: str, package: str, real: dict[str, str]) -> None:
        directory, name = os.path.split(path.rstrip("/"))
        if not name:
            return
        canonical = real.get(directory)
        if canonical is None:
            canonical = real[directory] = os.path.realpath(directory)
        names = self.owners_by_dir.setdefault(canonical, {})
        old = names.get(name)
        names[name] = package if old is None or old == package else SHARED


class DpkgIndex(Index):
    kind = "dpkg"

    def __init__(self, info: Path | None = None, status: Path | None = None,
                 diversions: Path | None = None) -> None:
        super().__init__()
        # Read when made, not when defined: the tests put their own in place.
        self.info = info or DPKG_INFO
        self.status = status or DPKG_STATUS
        self.diversions = diversions or DPKG_DIVERSIONS

    def stamp(self) -> float:
        try:
            return self.status.stat().st_mtime
        except OSError:
            return 0.0

    def _list(self, package: str) -> Path:
        plain = self.info / f"{package}.list"
        if plain.exists():
            return plain
        found = sorted(self.info.glob(f"{package}:*.list"))
        return found[0] if found else plain

    def build(self) -> None:
        self.packages = read_dpkg_status(self.status)
        real: dict[str, str] = {}
        for listing in self.info.glob("*.list"):
            package = listing.stem.split(":")[0]
            try:
                with open(listing, encoding="utf-8", errors="surrogateescape") as stream:
                    for line in stream:
                        path = line.rstrip("\n")
                        if path and path != "/.":
                            self._add(path, package, real)
            except OSError:
                continue
            entry = self.packages.setdefault(package, Package(package))
            if not entry.when:
                try:
                    entry.when = listing.stat().st_mtime
                except OSError:
                    pass
        for original, diverted, by in read_diversions(self.diversions):
            original_dir, original_name = os.path.split(original)
            diverted_dir, diverted_name = os.path.split(diverted)
            owner = self.owners_by_dir.get(os.path.realpath(original_dir), {}).get(original_name)
            if owner:
                self.owners_by_dir.setdefault(os.path.realpath(diverted_dir), {})[diverted_name] = owner
            if by and by != ":":
                self.owners_by_dir.setdefault(os.path.realpath(original_dir), {})[original_name] = by

    def files(self, package: str) -> list[str]:
        try:
            text = self._list(package).read_text("utf-8", "surrogateescape")
        except OSError:
            return []
        return [line for line in text.splitlines() if line and line != "/."]


def read_dpkg_status(path: Path) -> dict[str, Package]:
    """The installed packages in dpkg's ``status`` file, with versions and installed sizes."""
    found: dict[str, Package] = {}
    try:
        text = path.read_text("utf-8", "replace")
    except OSError:
        return found
    for stanza in text.split("\n\n"):
        fields: dict[str, str] = {}
        for line in stanza.splitlines():
            if line[:1] not in (" ", "\t") and ":" in line:
                key, _, value = line.partition(":")
                fields[key] = value.strip()
        if "Package" not in fields or "installed" not in fields.get("Status", "").split():
            continue
        size = int(fields["Installed-Size"]) * 1024 if fields.get("Installed-Size", "").isdigit() else 0
        found[fields["Package"]] = Package(fields["Package"], fields.get("Version", ""), size)
    return found


def read_diversions(path: Path) -> list[tuple[str, str, str]]:
    """dpkg's diversions: ``(original, diverted to, by package)``, ``:`` for a local one."""
    try:
        lines = path.read_text("utf-8", "surrogateescape").splitlines()
    except OSError:
        return []
    return [(lines[i], lines[i + 1], lines[i + 2]) for i in range(0, len(lines) - 2, 3)]


class PacmanIndex(Index):
    kind = "pacman"

    def __init__(self, local: Path | None = None) -> None:
        super().__init__()
        self.local = local or PACMAN_LOCAL

    def stamp(self) -> float:
        try:
            return self.local.stat().st_mtime
        except OSError:
            return 0.0

    def _sections(self, path: Path) -> dict[str, list[str]]:
        sections: dict[str, list[str]] = {}
        current = None
        try:
            lines = path.read_text("utf-8", "surrogateescape").splitlines()
        except OSError:
            return sections
        for line in lines:
            if line.startswith("%") and line.endswith("%"):
                current = sections.setdefault(line.strip("%"), [])
            elif line and current is not None:
                current.append(line)
        return sections

    def build(self) -> None:
        real: dict[str, str] = {}
        for entry in self.local.iterdir() if self.local.is_dir() else ():
            desc = self._sections(entry / "desc")
            name = (desc.get("NAME") or [""])[0]
            if not name:
                continue
            size = (desc.get("SIZE") or ["0"])[0]
            when = (desc.get("INSTALLDATE") or ["0"])[0]
            self.packages[name] = Package(name, (desc.get("VERSION") or [""])[0],
                                          int(size) if size.isdigit() else 0, float(when) if when.isdigit() else 0.0)
            for path in self._sections(entry / "files").get("FILES", ()):
                self._add("/" + path, name, real)

    def files(self, package: str) -> list[str]:
        for entry in self.local.iterdir() if self.local.is_dir() else ():
            if (self._sections(entry / "desc").get("NAME") or [""])[0] == package:
                return ["/" + path.rstrip("/") for path in self._sections(entry / "files").get("FILES", ())]
        return []


class RpmIndex(Index):
    """rpm's: asked per directory, the answers kept until the directory changes."""

    kind = "rpm"

    def __init__(self) -> None:
        super().__init__()
        self._asked: dict[str, tuple[float, dict[str, str]]] = {}

    def fresh(self) -> None:
        if not self.packages:
            self.packages = read_rpm_packages()

    def owners(self, directory: Path, names: list[str]) -> dict[str, str]:
        real = os.path.realpath(directory)
        try:
            stamp = os.stat(real).st_mtime
        except OSError:
            return {}
        with self._lock:
            known = self._asked.get(real)
        if known is None or known[0] != stamp:
            answers = {}
            if names:
                paths = [os.path.join(real, name) for name in names]
                try:
                    done = subprocess.run(["rpm", "-qf", "--qf", "%{NAME}\\n", "--", *paths], capture_output=True,
                                          text=True, timeout=30, stdin=subprocess.DEVNULL)
                    for name, line in zip(names, done.stdout.splitlines()):
                        if line and " " not in line:
                            answers[name] = line
                except (OSError, subprocess.TimeoutExpired):
                    pass
            known = (stamp, answers)
            with self._lock:
                self._asked[real] = known
        return {name: known[1][name] for name in names if name in known[1]}

    def files(self, package: str) -> list[str]:
        try:
            done = subprocess.run(["rpm", "-ql", "--", package], capture_output=True, text=True, timeout=30,
                                  stdin=subprocess.DEVNULL)
        except (OSError, subprocess.TimeoutExpired):
            return []
        return [line for line in done.stdout.splitlines() if line.startswith("/")]


def read_rpm_packages() -> dict[str, Package]:
    try:
        done = subprocess.run(["rpm", "-qa", "--qf", "%{NAME}\\t%{VERSION}-%{RELEASE}\\t%{SIZE}\\t%{INSTALLTIME}\\n"],
                              capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return {}
    found = {}
    for line in done.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) == 4:
            found[parts[0]] = Package(parts[0], parts[1], int(parts[2]) if parts[2].isdigit() else 0,
                                      float(parts[3]) if parts[3].isdigit() else 0.0)
    return found


_index: Index | None = None
_made = threading.Lock()


def system_index() -> Index | None:
    """This system's package database, made once; None where there is none this reads."""
    global _index
    with _made:
        if _index is None:
            if DPKG_INFO.is_dir():
                _index = DpkgIndex()
            elif PACMAN_LOCAL.is_dir():
                _index = PacmanIndex()
            elif shutil.which("rpm"):
                _index = RpmIndex()
        return _index


def available() -> str | None:
    """Why packages cannot be read here, or None."""
    from navkit.i18n import tr

    return None if system_index() is not None else tr("No dpkg, pacman or rpm package database was found")


def forget() -> None:
    global _index
    with _made:
        _index = None
