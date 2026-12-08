"""The ``ReversiRecord`` model: games won, lost and drawn against the computer.

A model has no hand-written half, so its generated module is the class itself, imported by name: the
package's ``models`` needs it before the plugin's components are registered (and while they are built).
"""

from navigator_plugin_reversi.reversi_record.reversi_record_nml import ReversiRecord

__all__ = ["ReversiRecord"]
