"""A collection's environments as the environments box edits them, read and written.

The box works on copies (:class:`Draft`) and changes nothing until OK; then
:func:`apply` -- on a thread -- writes each environment's file, deletes those
removed, and puts each secret's value in the keyring (an empty value taking it
out), its name alone in the file.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from navkit.i18n import tr

from navigator_plugin_api import collection, secrets
from navigator_plugin_api.bru import Entry


@dataclass
class Draft:
    """One environment as the box has it: every variable with its value, secret ones too."""

    name: str
    vars: list[Entry] = field(default_factory=list)
    secret: set[str] = field(default_factory=set)
    #: The name it had when read ("" for a new one).
    was: str = ""


@dataclass
class Changes:
    """What OK asks for: the environments as they are to be, and those to remove."""

    drafts: list[Draft]
    #: Environments read and removed: their files and their kept secrets go.
    removed: list[Draft]


def read(root: Path) -> list[Draft]:
    """The collection's environments, each secret's value from the keyring.  On a thread."""
    drafts = []
    for environment in collection.environments(root):
        values = secrets.values(root, environment.name, environment.secret, {})
        listed = {entry.key for entry in environment.vars}
        entries = [Entry(e.key, values.get(e.key, e.value) if e.key in environment.secret else e.value, e.enabled)
                   for e in environment.vars]
        entries += [Entry(name, values.get(name, "")) for name in environment.secret if name not in listed]
        drafts.append(Draft(environment.name, entries, set(environment.secret), environment.name))
    return drafts


def apply(root: Path, changes: Changes) -> list[str]:
    """*changes* written: the files, the keyring.  What could not be, said; on a thread."""
    problems = []

    def forget(name: str, keys: set[str]) -> None:
        path = root / collection.ENVIRONMENTS / f"{name}.bru"
        try:
            path.unlink(missing_ok=True)
        except OSError as error:
            problems.append(f"{path}: {error.strerror or error}")
        for key in keys:
            secrets.put(root, name, key, "")

    for draft in changes.removed:
        forget(draft.was, draft.secret)
    for draft in changes.drafts:
        if draft.was and draft.was != draft.name:
            forget(draft.was, draft.secret)
        plain = [entry for entry in draft.vars if entry.key not in draft.secret]
        secret_names = [entry.key for entry in draft.vars if entry.key in draft.secret]
        try:
            collection.write_environment(root, collection.Environment(draft.name, plain, secret_names))
        except OSError as error:
            problems.append(f"{draft.name}: {error.strerror or error}")
        for entry in draft.vars:
            if entry.key in draft.secret:
                why = secrets.put(root, draft.name, entry.key, entry.value)
                if why:
                    problems.append(tr("{name}'s secret {key}: {why}").format(name=draft.name, key=entry.key,
                                                                            why=why))
    return problems


__all__ = ["Changes", "Draft", "apply", "read"]
