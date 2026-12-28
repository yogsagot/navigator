"""The plugin index: the reviewed plugins, where their wheels are, and what each needs.

The index is ``index.json``, built from the reviewed entries in Navigator's
own repository (``plugin-index/entries``) by ``.github/workflows/plugin-index.yml``
-- when an entry changes, and every night -- and published on its ``gh-pages``
beside the website: navigatorfm.org's address first, the same branch's GitHub
Pages address after (:data:`DEFAULT_INDEXES`, else ``[plugins] index`` in
``navigator.ini``: addresses separated by commas, tried in turn).
The wheels themselves stay on PyPI or the author's GitHub releases; the index
pins each by sha256, so a wheel that changed is refused.

Schema 1::

    {"schema": 1, "generated": "2026-12-07T10:00:00Z",
     "plugins": {"git": {
        "name": "Git status", "description": "...", "homepage": "...", "license": "MIT",
        "maintainers": ["..."],
        "category": "development", "tags": ["git", "vcs"],    # optional: an index without them reads
        "versions": [{
            "version": "1.2.0", "api": 1, "navigator": ">=0.3,<0.5",
            "wheel": {"url": "https://files.pythonhosted.org/...whl" or "wheels/...whl", "sha256": "...", "size": 1},
            "locks": [{"python": "3.12", "platform": "any",
                       "dependencies": [{"name": "...", "version": "...", "url": "...", "sha256": "..."}]}]
        }]}}}

A lock is the dependency wheels the index's CI resolved for one Python
version and platform (``any`` when every one is pure Python; else a machine
such as ``linux_x86_64``), against Navigator's own requirements -- so the
client downloads and unpacks, and never resolves.

It is fetched only when asked for (``nav plugin search``, ``install ID``,
``update``, Options > Plugins' catalogue), kept in the cache with its ETag,
and verified with ``gpg`` against the key Navigator ships when both are there
(:func:`verify`).
"""

from __future__ import annotations

import hashlib
import json
import os
import platform as _platform
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from navigator.lib.plugins import manifest as manifests

__all__ = ["DEFAULT_INDEXES", "Index", "IndexError_", "Lock", "Release", "Entry", "addresses", "download", "fetch",
           "load", "verify"]

#: Where the index is published, tried in turn.
DEFAULT_INDEXES = (
    "https://navigatorfm.org/plugins/index.json",
    "https://yogsagot.github.io/navigator/plugins/index.json",
)
#: The schema this client reads.
SCHEMA = 1
#: Seconds a fetch may stall.
TIMEOUT = 30
#: The most a download may be.
MAX_DOWNLOAD = 512 * 1024 * 1024
#: The key the index is signed with, in Navigator's assets (``navigator/assets/``):
#: the release's own signing key, a copy of
#: ``packaging/linux/repo/navigator-fm-archive-keyring.asc`` (a test keeps the two
#: the same), so the plugin index and the apt/dnf repositories are vouched for alike.
KEY_ASSET = "plugin-index-key.asc"


class IndexError_(Exception):
    """The index cannot be had or used: why, for the user.  (Not ``IndexError``,
    which is the builtin.)"""


# -- what the index says ---------------------------------------------------------------------------------


@dataclass(frozen=True)
class Dependency:
    name: str
    version: str
    url: str
    sha256: str


@dataclass(frozen=True)
class Lock:
    """The dependency wheels the index resolved for one Python version and platform (``any``, or a machine
    such as ``linux_x86_64``)."""

    python: str
    platform: str
    dependencies: tuple[Dependency, ...] = ()


@dataclass(frozen=True)
class Release:
    """One version of a plugin in the index: its plugin API, the Navigator versions it is for, its wheel and
    its locks."""

    version: str
    api: int
    navigator: str
    url: str
    sha256: str
    size: int = 0
    locks: tuple[Lock, ...] = ()
    #: Its ``plugin.toml``'s ``platforms``: empty for every system.
    platforms: tuple[str, ...] = ()

    def lock_for(self, python: str | None = None, machine: str | None = None) -> Lock | None:
        """The lock for this Python (``3.12``) and machine (``linux_x86_64``):
        the machine's own, else ``any``; None when the index has neither."""
        python = python or f"{sys.version_info[0]}.{sys.version_info[1]}"
        machine = machine or this_machine()
        found = {(lock.python, lock.platform): lock for lock in self.locks}
        return found.get((python, machine)) or found.get((python, "any"))


@dataclass(frozen=True)
class Entry:
    """One plugin in the index: what it is, and its releases."""

    id: str
    name: str
    description: str = ""
    homepage: str = ""
    license: str = ""
    maintainers: tuple[str, ...] = ()
    releases: tuple[Release, ...] = ()
    #: Its ``plugin.toml``'s category (``manifest.CATEGORIES``; one this Navigator does not know reads as
    #: ``other``), ``""`` for none.
    category: str = ""
    #: Its ``plugin.toml``'s tags.
    tags: tuple[str, ...] = ()

    def usable(self, version: str | None = None, apis: Any = None, python: str | None = None,
               machine: str | None = None) -> list[Release]:
        """Its releases this Navigator can install, newest first: the plugin
        API spoken, this version (*version*, Navigator's) in the range, and a
        lock for this Python and machine, and this system among its platforms."""
        from navigator import __version__
        from navigator.plugin import SUPPORTED_APIS

        here = version or __version__
        supported = SUPPORTED_APIS if apis is None else apis
        found = [release for release in self.releases
                 if release.api in supported and manifests.matches(release.navigator, here)
                 and manifests.runs_here(release.platforms) and release.lock_for(python, machine) is not None]
        return sorted(found, key=lambda release: newer_key(release.version), reverse=True)

    def release(self, version: str) -> Release | None:
        """The release of *version*, or None."""
        return next((release for release in self.releases if release.version == version), None)


@dataclass
class Index:
    """The plugin index as read: its plugins by id, and where it came from and whether it was verified."""

    plugins: dict[str, Entry] = field(default_factory=dict)
    generated: str = ""
    #: Where it came from.
    address: str = ""
    #: ``True`` verified with the shipped key, ``False`` not signed or not
    #: checked (said in :attr:`notes`); a bad signature never gets this far.
    verified: bool = False
    notes: list[str] = field(default_factory=list)

    def search(self, text: str = "", category: str = "") -> list[Entry]:
        """The plugins whose id, name, description or tags hold every word of *text* (case ignored), of
        *category* when given, by id; all of them for no words and no category."""
        words = text.lower().split()
        return [entry for entry in sorted(self.plugins.values(), key=lambda each: each.id)
                if (not category or entry.category == category)
                and all(word in f"{entry.id} {entry.name} {entry.description} {' '.join(entry.tags)}".lower()
                        for word in words)]

    def categories(self) -> list[str]:
        """The categories its plugins name, in ``manifest.CATEGORIES``' order."""
        named = {entry.category for entry in self.plugins.values() if entry.category}
        return [category for category in manifests.CATEGORIES if category in named]


def newer_key(version: str) -> tuple[int, ...]:
    """A version's order: its release numbers (``manifest`` compares them so)."""
    try:
        return manifests._release(version)
    except ValueError:
        return ()


def this_machine() -> str:
    """This machine as a lock names it: ``linux_x86_64``, ``linux_aarch64``..."""
    return f"{sys.platform}_{_platform.machine().lower()}"


def _absolute(url: str, address: str) -> str:
    """*url* as the index wrote it -- absolute (PyPI's), or relative to the index
    (``wheels/x.whl``, the plugins built with it) -- made absolute against
    *address*, the index's own."""
    return urllib.parse.urljoin(address, url) if address else url


def parse(data: Any, address: str = "") -> Index:
    """*data*, ``index.json`` decoded, read into an :class:`Index`;
    :class:`IndexError_` for one of another schema or one that is not one.
    An entry or release that does not read is left out, the rest kept."""
    if not isinstance(data, dict) or not isinstance(data.get("plugins"), dict):
        raise IndexError_(f"{address or 'the index'} is not a plugin index")
    if data.get("schema") != SCHEMA:
        raise IndexError_(f"{address or 'the index'} is schema {data.get('schema')}; this Navigator reads {SCHEMA}"
                          " -- a newer Navigator reads it")
    index = Index(generated=str(data.get("generated", "")), address=address)
    for plugin_id, raw in data["plugins"].items():
        try:
            if not manifests.ID.match(plugin_id):
                raise ValueError("not an id")
            releases = []
            for version in raw.get("versions", []):
                wheel = version["wheel"]
                locks = tuple(Lock(str(lock["python"]), str(lock["platform"]),
                                   tuple(Dependency(str(each["name"]), str(each["version"]),
                                                    _absolute(str(each["url"]), address), str(each["sha256"]))
                                         for each in lock.get("dependencies", [])))
                              for lock in version.get("locks", []))
                releases.append(Release(str(version["version"]), int(version["api"]), str(version.get("navigator", "")),
                                        _absolute(str(wheel["url"]), address), str(wheel["sha256"]),
                                        int(wheel.get("size", 0)), locks,
                                        tuple(str(each) for each in version.get("platforms", []))))
            category = str(raw.get("category", "") or "")
            if category and category not in manifests.CATEGORIES:
                category = "other"  # a newer Navigator's category: listed, under Other
            index.plugins[plugin_id] = Entry(plugin_id, str(raw.get("name", plugin_id)), str(raw.get("description", "")),
                                             str(raw.get("homepage", "")), str(raw.get("license", "")),
                                             tuple(str(each) for each in raw.get("maintainers", [])), tuple(releases),
                                             category, tuple(str(each) for each in raw.get("tags", [])))
        except (KeyError, TypeError, ValueError) as error:
            index.notes.append(f"{plugin_id}: left out, its entry does not read ({error})")
    return index


# -- where it is, fetching it ---------------------------------------------------------------------------


def addresses(settings: Any = None) -> list[str]:
    """``[plugins] index`` -- addresses separated by commas -- else :data:`DEFAULT_INDEXES`."""
    if settings is None:
        from navigator.settings import SETTINGS as settings
    text = settings.extras.get("plugins", {}).get("index", "")
    given = [part.strip() for part in text.split(",") if part.strip()]
    return given or list(DEFAULT_INDEXES)


def _cache() -> Path:
    from navigator.settings import cache_dir

    return cache_dir() / "plugin-index"


def _open(address: str, headers: dict[str, str] | None = None) -> Any:
    """*address* opened: ``https://`` (``http://`` refused: the index says
    what code to run) or ``file://`` (a mirror on disk, a test)."""
    scheme = urllib.parse.urlsplit(address).scheme
    if scheme not in ("https", "file"):
        raise IndexError_(f"{address}: only https:// and file:// addresses are fetched")
    request = urllib.request.Request(address, headers={"User-Agent": "navigator-plugin-installer", **(headers or {})})
    return urllib.request.urlopen(request, timeout=TIMEOUT)


def _read(address: str) -> tuple[bytes, str | None]:
    """*address*'s bytes -- from the cache when its ETag says unchanged -- and the ETag."""
    folder = _cache() / hashlib.sha256(address.encode()).hexdigest()[:16]
    body, tag_file = folder / "index.json", folder / "etag"
    headers = {}
    if body.is_file() and tag_file.is_file():
        headers["If-None-Match"] = tag_file.read_text(encoding="utf-8").strip()
    try:
        with _open(address, headers) as response:
            data = response.read(MAX_DOWNLOAD + 1)
            etag = response.headers.get("ETag") if hasattr(response, "headers") else None
    except urllib.error.HTTPError as error:
        if error.code == 304 and body.is_file():
            return body.read_bytes(), headers.get("If-None-Match")
        raise IndexError_(f"{address}: {error.code} {error.reason}") from error
    except (OSError, ValueError) as error:
        raise IndexError_(f"{address}: {getattr(error, 'reason', None) or error}") from error
    if len(data) > MAX_DOWNLOAD:
        raise IndexError_(f"{address} is too big to be an index")
    if etag:
        folder.mkdir(parents=True, exist_ok=True)
        body.write_bytes(data)
        tag_file.write_text(etag, encoding="utf-8")
    return data, etag


def fetch(where: list[str] | None = None, *, key: Path | None = None) -> Index:
    """The index from the first of *where* (:func:`addresses`) that gives
    one, verified (:func:`verify`).  :class:`IndexError_` naming each failure
    when none does; a bad signature is a failure, not a fallback."""
    failures = []
    for address in where or addresses():
        try:
            data, _ = _read(address)
            try:
                signature, _ = _read(address + ".asc")
            except IndexError_:
                signature = None
            verified, note = verify(data, signature, key)
            index = parse(json.loads(data.decode("utf-8")), address)
        except (IndexError_, ValueError, UnicodeDecodeError) as error:
            failures.append(str(error))
            continue
        index.verified = verified
        if note:
            index.notes.insert(0, note)
        return index
    raise IndexError_("no plugin index could be read: " + "; ".join(failures))


def load(path: Path) -> Index:
    """An ``index.json`` on disk (the builder's, a test's), unverified."""
    return parse(json.loads(path.read_text(encoding="utf-8")), path.resolve().as_uri())


# -- the signature ---------------------------------------------------------------------------------------


def shipped_key() -> Path | None:
    """The index's public key as Navigator ships it, or None before one is."""
    from importlib import resources

    try:
        resource = resources.files("navigator.assets") / KEY_ASSET
        if resource.is_file():
            with resources.as_file(resource) as path:
                return Path(path)
    except (ModuleNotFoundError, FileNotFoundError):
        pass
    return None


def verify(data: bytes, signature: bytes | None, key: Path | None = None) -> tuple[bool, str]:
    """Whether *data* is signed by *key* (:func:`shipped_key` unless given),
    and a note when it could not be told.  :class:`IndexError_` for a
    signature that does not match: that index is not used.  Without a key,
    a signature or ``gpg``, the index is used on HTTPS's word and the
    sha256 pins it holds, and the note says so."""
    key = key or shipped_key()
    if key is None:
        return False, "the plugin index is not verified: this Navigator ships no key for it"
    if signature is None:
        return False, "the plugin index is not signed"
    gpg = shutil.which("gpg")
    if gpg is None:
        return False, "the plugin index's signature is not checked: gpg is not installed"
    with tempfile.TemporaryDirectory(prefix="navigator-gpg-") as home:
        os.chmod(home, 0o700)
        data_path, signature_path = Path(home) / "index.json", Path(home) / "index.json.asc"
        data_path.write_bytes(data)
        signature_path.write_bytes(signature)
        base = [gpg, "--homedir", home, "--batch", "--no-tty", "--quiet"]
        imported = subprocess.run([*base, "--import", str(key)], capture_output=True, timeout=30)
        if imported.returncode != 0:
            return False, f"the plugin index's key would not import: {imported.stderr.decode(errors='replace')}"
        checked = subprocess.run([*base, "--status-fd", "1", "--verify", str(signature_path), str(data_path)],
                                 capture_output=True, timeout=30)
    status = checked.stdout.decode(errors="replace")
    if checked.returncode == 0 and "[GNUPG:] GOODSIG" in status and "[GNUPG:] VALIDSIG" in status:
        return True, ""
    raise IndexError_("the plugin index's signature does not match its key; it is not used")


# -- downloading what it names ---------------------------------------------------------------------------


def download(url: str, sha256: str, out: Any = None) -> Path:
    """*url*'s file, checked against *sha256* -- in the cache by that hash,
    so it is fetched once.  :class:`IndexError_` when it cannot be had or is
    not what the index pinned."""
    name = Path(urllib.parse.unquote(urllib.parse.urlsplit(url).path)).name
    if not name.endswith((".whl", ".zip")):
        raise IndexError_(f"{url}: not a wheel's or zip's address")
    from navigator.settings import cache_dir

    folder = cache_dir() / "plugin-downloads" / sha256[:32]
    target = folder / name
    if target.is_file() and _sha256(target) == sha256:
        return target
    folder.mkdir(parents=True, exist_ok=True)
    partial = folder / (name + ".part")
    if out is not None:
        print(f"Fetching {url}", file=out)
    try:
        with _open(url) as response, partial.open("wb") as file:
            total = 0
            while block := response.read(1 << 16):
                total += len(block)
                if total > MAX_DOWNLOAD:
                    raise IndexError_(f"{url} is more than {MAX_DOWNLOAD >> 20} MB")
                file.write(block)
    except (OSError, ValueError) as error:
        partial.unlink(missing_ok=True)
        raise IndexError_(f"{url}: {getattr(error, 'reason', None) or error}") from error
    if _sha256(partial) != sha256:
        partial.unlink(missing_ok=True)
        raise IndexError_(f"{name} is not the file the index pinned (sha256 differs); not installed")
    partial.replace(target)
    return target


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for block in iter(lambda: file.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()



# -- installing from it ----------------------------------------------------------------------------------


def choose(index: Index, plugin_id: str, version: str | None = None) -> tuple[Entry, Release, Lock]:
    """What installing *plugin_id* (at *version*, else the newest this
    Navigator can) takes from *index*: :class:`IndexError_` saying why when
    nothing fits."""
    entry = index.plugins.get(plugin_id)
    if entry is None:
        raise IndexError_(f"the plugin index has no {plugin_id}")
    usable = entry.usable()
    if version is not None:
        if entry.release(version) is None:
            raise IndexError_(f"the plugin index has no {plugin_id} {version}")
        usable = [release for release in usable if release.version == version]
        if not usable:
            raise IndexError_(f"{plugin_id} {version} is not for this Navigator, Python or machine")
    if not usable:
        raise IndexError_(f"no release of {plugin_id} is for this Navigator, Python or machine")
    release = usable[0]
    lock = release.lock_for()
    assert lock is not None  # usable() kept only releases with one
    return entry, release, lock


def install(index: Index, plugin_id: str, version: str | None = None, *, out: Any = None,
            have: dict[str, str] | None = None, where: Path | None = None) -> Any:
    """*plugin_id* from *index*, with its locked dependencies, into the store:
    each wheel downloaded and checked against the sha256 the index pinned.
    Reviewed: the index vouched for it.  The ``store.Outcome``."""
    from navigator.lib.plugins import store

    _, release, lock = choose(index, plugin_id, version)
    have = store.environment() if have is None else have
    plugin = download(release.url, release.sha256, out)
    from navigator.lib.plugins.wheel import canonical

    # What Navigator's Python has already, at that version, is not fetched again.
    dependencies = [download(each.url, each.sha256, out) for each in lock.dependencies
                    if have.get(canonical(each.name)) != each.version]
    return store.install_wheels(plugin, dependencies, source=f"index:{plugin_id}", unreviewed=False, where=where,
                                have=have)


def updates(index: Index, where: Path | None = None) -> list[tuple[Any, Release]]:
    """The store's plugins the index has a newer usable release of: those it
    installed (``source`` ``index:``); one from a file is the user's to
    replace."""
    from navigator.lib.plugins import store

    found = []
    for record in store.installed(where):
        if record.removing or not record.source.startswith("index:"):
            continue
        entry = index.plugins.get(record.id)
        usable = entry.usable() if entry is not None else []
        if usable and newer_key(usable[0].version) > newer_key(record.version):
            found.append((record, usable[0]))
    return found
