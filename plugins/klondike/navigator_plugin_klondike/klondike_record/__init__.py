"""The ``KlondikeRecord`` model: deals played and won.

A model has no hand-written half, so its generated module is the class itself, imported by name: the
package's ``models`` needs it before the plugin's components are registered (and while they are built).
"""

from navigator_plugin_klondike.klondike_record.klondike_record_nml import KlondikeRecord

__all__ = ["KlondikeRecord"]
