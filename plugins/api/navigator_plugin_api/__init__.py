"""An HTTP API client for Navigator, in Bruno's manner: a collection is a folder of ``.bru`` request files.

A plugin (``plugin.toml``'s entry is :class:`ApiPlugin`).  Not DN's: a departure,
asked for.  The model is plain Python with no user interface -- the ``.bru``
language (:mod:`.bru`), a request (:mod:`.request`), a collection on the disk
(:mod:`.collection`), ``{{variables}}`` (:mod:`.variables`) and ``curl`` command
lines (:mod:`.curl`); sending, the windows and the importers build on it.
"""

from __future__ import annotations

from navigator.plugin import Plugin


class ApiPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""


__all__ = ["ApiPlugin"]
