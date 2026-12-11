"""An HTTP API client for Navigator, in Bruno's manner: a collection is a folder of ``.bru`` request files.

A plugin (``plugin.toml``'s entry is :class:`ApiPlugin`).  Not DN's: a departure,
asked for.  The model is plain Python with no user interface -- the ``.bru``
language (:mod:`.bru`), a request (:mod:`.request`), a collection on the disk
(:mod:`.collection`), ``{{variables}}`` (:mod:`.variables`), ``curl`` command
lines (:mod:`.curl`), sending (:mod:`.send`, :mod:`.auth`, :mod:`.secrets`) and the
history of what was sent (:mod:`.history`); the windows and the importers build on it.
"""

from __future__ import annotations

from navigator.plugin import Plugin

from navigator_plugin_api.history_entry import HistoryEntry


class ApiPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    #: The history of what was sent (``plugin_api_history``).
    models = (HistoryEntry,)


__all__ = ["ApiPlugin"]
