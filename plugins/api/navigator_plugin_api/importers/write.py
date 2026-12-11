"""A collection made on the disk from what an importer read: folders, requests, environments.

:func:`write` makes a new folder under *target* -- named after the collection,
another name when that one is taken -- with ``bruno.json``, a
``collection.bru`` for what every request inherits, a ``folder.bru`` and the
requests' ``.bru`` files in each folder (their names made safe for a file
system, numbered when two are alike), and ``environments/``.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from navigator_plugin_api import bru, collection
from navigator_plugin_api.bru import Entry
from navigator_plugin_api.request import AUTH_FIELDS, Request, new_file

#: What a name cannot keep in a file's name.
_UNSAFE = re.compile(r'[\\/:*?"<>|\x00-\x1f]+')
#: How long a file's name may grow.
NAME_LIMIT = 80


@dataclass
class Folder:
    """A folder of requests: its name, what is in it in order, and what its requests inherit."""

    name: str
    items: list[Folder | Request] = field(default_factory=list)
    headers: list[Entry] = field(default_factory=list)
    auth_mode: str = ""
    auth: dict[str, str] = field(default_factory=dict)
    docs: str = ""


@dataclass
class Tree:
    """A whole collection: its root folder, its own variables, and its environments."""

    root: Folder
    vars: list[Entry] = field(default_factory=list)
    environments: list[collection.Environment] = field(default_factory=list)

    def count(self) -> int:
        """How many requests it holds."""
        def walk(folder: Folder) -> int:
            return sum(walk(item) if isinstance(item, Folder) else 1 for item in folder.items)
        return walk(self.root)


def safe_name(name: str, fallback: str = "untitled") -> str:
    """*name* as a file's or folder's name: no slashes or controls, no leading dot, not too long."""
    cleaned = _UNSAFE.sub("-", name).strip().strip(".").strip()
    return (cleaned[:NAME_LIMIT].rstrip() or fallback)


def _free(folder: Path, stem: str, suffix: str = "") -> Path:
    path = folder / f"{stem}{suffix}"
    number = 2
    while path.exists():
        path = folder / f"{stem} {number}{suffix}"
        number += 1
    return path


def _settings_blocks(source: Folder, *, meta: tuple[str, int] | None) -> list[tuple[str, list[Entry] | str | list[str]]]:
    blocks: list[tuple[str, list[Entry] | str | list[str]]] = []
    if meta is not None:
        blocks.append(("meta", [Entry("name", meta[0]), Entry("seq", str(meta[1]))]))
    if source.headers:
        blocks.append(("headers", source.headers))
    if source.auth_mode and source.auth_mode in AUTH_FIELDS:
        blocks.append(("auth", [Entry("mode", source.auth_mode)]))
        keys = AUTH_FIELDS[source.auth_mode]
        blocks.append((f"auth:{source.auth_mode}",
                       [Entry(key, source.auth.get(key, "")) for key in keys]
                       + [Entry(key, value) for key, value in source.auth.items() if key not in keys]))
    elif source.auth_mode == "none":
        blocks.append(("auth", [Entry("mode", "none")]))
    if source.docs:
        blocks.append(("docs", source.docs))
    return blocks


def write(tree: Tree, target: Path) -> Path:
    """*tree* made a collection in a new folder under *target*; the folder."""
    root = _free(target, safe_name(tree.root.name, "collection"))
    collection.make(root, tree.root.name)
    blocks = _settings_blocks(tree.root, meta=None)
    if tree.vars:
        blocks.append(("vars:pre-request", tree.vars))
    if blocks:
        (root / collection.COLLECTION_FILE).write_text(bru.dumps(blocks), encoding="utf-8")
    for environment in tree.environments:
        collection.write_environment(root, collection.Environment(safe_name(environment.name, "environment"),
                                                                  environment.vars, environment.secret))
    _write_items(tree.root.items, root)
    return root


def _write_items(items: list[Folder | Request], folder: Path) -> None:
    for seq, item in enumerate(items, start=1):
        if isinstance(item, Folder):
            sub = _free(folder, safe_name(item.name, "folder"))
            sub.mkdir(parents=True)
            (sub / collection.FOLDER_FILE).write_text(bru.dumps(_settings_blocks(item, meta=(item.name, seq))),
                                                      encoding="utf-8")
            _write_items(item.items, sub)
        else:
            item.seq = seq
            path = _free(folder, safe_name(item.name, "request"), ".bru")
            path.write_text(new_file(item), encoding="utf-8")


__all__ = ["Folder", "NAME_LIMIT", "Tree", "safe_name", "write"]
