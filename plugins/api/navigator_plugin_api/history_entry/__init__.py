"""The ``HistoryEntry`` model: a request the API client sent, and what came back.

A model has no hand-written half, so its generated module is the class itself, imported by name: the
package's ``models`` needs it before the plugin's components are registered (and while they are built).
"""

from navigator_plugin_api.history_entry.history_entry_nml import HistoryEntry

__all__ = ["HistoryEntry"]
