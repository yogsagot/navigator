"""The ``FifteenScore`` model: the fifteen puzzle's best games.

A model has no hand-written half, so its generated module is the class itself, imported by name: the
package's ``models`` needs it before the plugin's components are registered (and while they are built).
"""

from navigator_plugin_fifteen.fifteen_score.fifteen_score_nml import FifteenScore

__all__ = ["FifteenScore"]
