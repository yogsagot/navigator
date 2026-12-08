"""The ``MinesScore`` model: Mines' best times.

A model has no hand-written half, so its generated module is the class itself, imported by name: the
package's ``models`` needs it before the plugin's components are registered (and while they are built).
"""

from navigator_plugin_mines.mines_score.mines_score_nml import MinesScore

__all__ = ["MinesScore"]
