"""A Bruno collection on the disk: its root, what its folders give their requests, its environments.

A collection is a folder holding ``bruno.json``; every ``.bru`` under it but
those in ``environments/`` and the ``collection.bru``/``folder.bru`` files is a
request.  What a request inherits comes from the root down to its folder:

- ``collection.bru`` and each folder's ``folder.bru``: ``headers`` (a nearer
  one wins, key by key), ``auth`` (the nearest that sets one; a request's
  ``inherit`` takes it), ``vars:pre-request``;
- ``environments/NAME.bru``: an environment's ``vars``, and in ``vars:secret``
  the names whose values are kept out of the file (:mod:`.secrets`);
- ``.env`` beside ``bruno.json``: what ``{{process.env.X}}`` reads first.

Everything here reads the disk: call it on a thread.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path

from navigator_plugin_api import bru
from navigator_plugin_api.bru import BruFile, Entry
from navigator_plugin_api.request import AUTH_FIELDS, Request, from_bru

#: The file that makes a folder a collection.
MARKER = "bruno.json"
#: What a collection's and a folder's own settings are kept in.
COLLECTION_FILE = "collection.bru"
FOLDER_FILE = "folder.bru"
#: The folder of environments, under the root.
ENVIRONMENTS = "environments"


def root_of(path: Path) -> Path | None:
    """The collection *path* (a file or folder) is in: the nearest folder,
    itself or above, holding ``bruno.json``; None when there is none."""
    folder = path if path.is_dir() else path.parent
    for candidate in (folder, *folder.parents):
        if (candidate / MARKER).is_file():
            return candidate
    return None


def name_of(root: Path) -> str:
    """The collection's name: ``bruno.json``'s ``name``, else its folder's."""
    try:
        data = json.loads((root / MARKER).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return root.name
    return str(data.get("name") or root.name) if isinstance(data, dict) else root.name


def make(root: Path, name: str) -> None:
    """*root* made a collection called *name* (``bruno.json``), the folder made if need be."""
    root.mkdir(parents=True, exist_ok=True)
    marker = root / MARKER
    if not marker.exists():
        marker.write_text(json.dumps({"version": "1", "name": name, "type": "collection",
                                      "ignore": ["node_modules", ".git"]}, indent=2) + "\n", encoding="utf-8")


def read(path: Path) -> BruFile | None:
    """*path* read as ``.bru``, None when it is not there."""
    try:
        return bru.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None


@dataclass
class Inherited:
    """What a request takes from its folders and its collection."""

    headers: list[Entry] = field(default_factory=list)
    auth_mode: str = "none"
    auth: dict[str, str] = field(default_factory=dict)
    vars: dict[str, str] = field(default_factory=dict)
    #: Folder by folder, root first: each one's ``vars:pre-request``.
    layers: list[dict[str, str]] = field(default_factory=list)


def inherited(request_path: Path, root: Path | None = None) -> Inherited:
    """What *request_path* inherits, root first, nearer folders over it."""
    root = root if root is not None else root_of(request_path)
    found = Inherited()
    if root is None:
        return found
    folders = [root]
    relative = request_path.parent.relative_to(root) if request_path.parent != root else Path()
    walk = root
    for part in relative.parts:
        walk = walk / part
        folders.append(walk)
    headers: dict[str, Entry] = {}
    for folder in folders:
        file = read(folder / (COLLECTION_FILE if folder == root else FOLDER_FILE))
        if file is None:
            found.layers.append({})  # a layer every folder, so the first is always the collection's
            continue
        for entry in file.dict("headers", enabled_only=True):
            headers[entry.key.lower()] = entry
        mode = _auth_mode(file)
        if mode and mode != "inherit":
            found.auth_mode = mode
            found.auth = {entry.key: entry.value for entry in file.dict(f"auth:{mode}")}
        layer = {entry.key: entry.value for entry in file.dict("vars:pre-request", enabled_only=True)}
        found.layers.append(layer)
        found.vars.update(layer)
    found.headers = list(headers.values())
    return found


def _auth_mode(file: BruFile) -> str:
    """A collection's or folder's auth mode: its ``auth { mode: ... }``, else
    the only ``auth:*`` block it has."""
    mode = file.value("auth", "mode")
    if mode:
        return mode
    present = [name for name in AUTH_FIELDS if file.get(f"auth:{name}") is not None]
    return present[0] if len(present) == 1 else ""


@dataclass
class Environment:
    """One environment: its *name* (the file's stem), its variables, and the names kept secret."""

    name: str
    vars: list[Entry] = field(default_factory=list)
    secret: list[str] = field(default_factory=list)
    path: Path | None = None

    def values(self) -> dict[str, str]:
        """The enabled variables, secret ones as written in the file (usually empty)."""
        return {entry.key: entry.value for entry in self.vars if entry.enabled}


def environments(root: Path) -> list[Environment]:
    """The collection's environments, by name."""
    folder = root / ENVIRONMENTS
    found = []
    for path in sorted(folder.glob("*.bru")) if folder.is_dir() else ():
        file = read(path)
        if file is None:
            continue
        block = file.get("vars:secret")
        secret = list(block.value) if block is not None and isinstance(block.value, list) else []
        found.append(Environment(path.stem, file.dict("vars"), [str(name) for name in secret], path))
    return found


def write_environment(root: Path, environment: Environment) -> Path:
    """*environment* written to ``environments/NAME.bru``, what else the file holds kept."""
    path = root / ENVIRONMENTS / f"{environment.name}.bru"
    path.parent.mkdir(parents=True, exist_ok=True)
    file = read(path) or BruFile(tail="\n")
    file.set("vars", list(environment.vars))
    file.set("vars:secret", list(environment.secret) if environment.secret else None)
    path.write_text(file.dumps(), encoding="utf-8")
    return path


def dotenv(root: Path) -> dict[str, str]:
    """``.env`` beside ``bruno.json``: ``NAME=value`` lines, ``#`` comments,
    quotes taken off; empty when there is none."""
    try:
        text = (root / ".env").read_text(encoding="utf-8")
    except OSError:
        return {}
    found = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.removeprefix("export ").strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        found[key] = value
    return found


@dataclass
class Item:
    """A request file or a folder in a collection's listing."""

    path: Path
    name: str
    seq: int
    folder: bool
    method: str = ""
    children: list[Item] = field(default_factory=list)


def requests(root: Path, folder: Path | None = None) -> list[Item]:
    """The requests and folders under *folder* (the root by default), each
    level in ``seq`` order, then by name."""
    folder = folder or root
    found = []
    for path in sorted(folder.iterdir()) if folder.is_dir() else ():
        if path.name.startswith("."):
            continue
        if path.is_dir():
            if folder == root and path.name in (ENVIRONMENTS, "node_modules"):
                continue
            meta = read(path / FOLDER_FILE)
            seq = meta.value("meta", "seq", "0") if meta is not None else "0"
            name = (meta.value("meta", "name") if meta is not None else "") or path.name
            found.append(Item(path, name, int(seq) if seq.isdigit() else 0, True,
                              children=requests(root, path)))
        elif path.suffix == ".bru" and path.name not in (COLLECTION_FILE, FOLDER_FILE):
            try:
                file = read(path)
            except bru.BruError:
                continue
            if file is None:
                continue
            request = from_bru(file, name=path.stem)
            found.append(Item(path, request.name, request.seq, False, request.method))
    found.sort(key=lambda item: (item.seq, item.name.casefold()))
    return found


def load(path: Path) -> tuple[Request, BruFile]:
    """The request in *path*, and the file it was read from (to write it back into)."""
    file = read(path)
    if file is None:
        raise FileNotFoundError(path)
    return from_bru(file, name=path.stem), file


def next_seq(folder: Path) -> int:
    """The ``seq`` a new request in *folder* takes: one past the highest there."""
    highest = 0
    for path in folder.glob("*.bru") if folder.is_dir() else ():
        if path.name in (COLLECTION_FILE, FOLDER_FILE):
            continue
        try:
            file = read(path)
        except bru.BruError:
            continue
        seq = file.value("meta", "seq", "0") if file is not None else "0"
        if seq.isdigit():
            highest = max(highest, int(seq))
    return highest + 1


def process_env() -> dict[str, str]:
    """The process's own environment (what ``{{process.env.X}}`` reads after ``.env``)."""
    return dict(os.environ)


__all__ = ["COLLECTION_FILE", "ENVIRONMENTS", "Environment", "FOLDER_FILE", "Inherited", "Item", "MARKER", "dotenv",
           "environments", "inherited", "load", "make", "name_of", "next_seq", "process_env", "read", "requests",
           "root_of", "write_environment"]
