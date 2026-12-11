"""``{{name}}`` in a request, filled in from its variables in Bruno's order.

Nearest first, as Bruno ranks them: the request's own ``vars:pre-request``,
then each folder's from the nearest up, then the environment chosen, then the
collection's own (``collection.bru``), then ``{{process.env.NAME}}`` -- the
collection's ``.env`` first, then the process's environment.  A name nothing sets is left as written and listed
(:attr:`Resolved.missing`), so the request goes out showing what was not filled
in rather than with a hole.  A value may itself hold ``{{...}}``, filled in the
same way, a few levels deep at most.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Mapping, Sequence

#: ``{{ name }}``: letters, digits and ``_ . -`` inside, blanks around allowed.
PATTERN = re.compile(r"\{\{\s*([A-Za-z_][\w.\-]*)\s*\}\}")
#: How many times a value is filled in again for the ``{{...}}`` it brings.
DEPTH = 5
#: ``{{process.env.NAME}}``'s prefix.
PROCESS = "process.env."


@dataclass
class Scope:
    """What names mean for one request: *layers* nearest first, then *process*."""

    layers: Sequence[Mapping[str, str]] = ()
    process: Mapping[str, str] = field(default_factory=dict)

    def lookup(self, name: str) -> str | None:
        """*name*'s value, or None when nothing sets it."""
        if name.startswith(PROCESS):
            return self.process.get(name[len(PROCESS):])
        for layer in self.layers:
            if name in layer:
                return layer[name]
        return None


@dataclass
class Resolved:
    """A text filled in, and the names that were not."""

    text: str
    missing: list[str] = field(default_factory=list)


def resolve(text: str, scope: Scope) -> Resolved:
    """*text* with every ``{{name}}`` *scope* knows filled in."""
    missing: list[str] = []

    def fill(value: str, depth: int) -> str:
        def one(match: re.Match[str]) -> str:
            name = match.group(1)
            found = scope.lookup(name)
            if found is None:
                if name not in missing:
                    missing.append(name)
                return match.group(0)
            return fill(found, depth + 1) if depth < DEPTH and "{{" in found else found
        return PATTERN.sub(one, value)

    return Resolved(fill(text, 0), missing)


def names_in(text: str) -> list[str]:
    """The names *text* asks for, each once, in order."""
    found: list[str] = []
    for match in PATTERN.finditer(text):
        if match.group(1) not in found:
            found.append(match.group(1))
    return found


def scope_for(request_vars: Mapping[str, str], layers: Sequence[Mapping[str, str]],
              environment: Mapping[str, str], dotenv: Mapping[str, str], process: Mapping[str, str]) -> Scope:
    """A request's scope.  *layers* are as
    :func:`~navigator_plugin_api.collection.inherited` lists them, root first:
    the collection's, then each folder's down to the request's.  So: the
    request's own vars, its folders' nearest first, the environment, the
    collection's; ``process.env`` from *dotenv* over *process*."""
    layers = list(layers)
    collection, folders = (layers[0], layers[1:]) if layers else ({}, [])
    return Scope([request_vars, *reversed(folders), environment, collection], {**process, **dotenv})


__all__ = ["DEPTH", "PATTERN", "Resolved", "Scope", "names_in", "resolve", "scope_for"]
