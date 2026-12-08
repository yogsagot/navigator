"""The ``SudokuScore`` model: Sudoku's best times.

A model has no hand-written half, so its generated module is the class itself, imported by name: the
package's ``models`` needs it before the plugin's components are registered (and while they are built).
"""

from navigator_plugin_sudoku.sudoku_score.sudoku_score_nml import SudokuScore

__all__ = ["SudokuScore"]
