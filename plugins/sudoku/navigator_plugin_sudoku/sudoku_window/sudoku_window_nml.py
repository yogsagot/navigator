# navml: generated
"""Generated from ``sudoku_window.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

#: Everything the generator needs for itself is underscored, so a document may
#: import any name at all without colliding with it -- there is no reserved
#: word.  A bare ``Label:`` head is what asks for ``_Component``; markup
#: never names it.  See *Importing another component* in navml/DESIGN.md.
from typing import Any as _Any

from navkit.i18n import tr as _tr
from navkit.reactive import bind as _bind

from navml.component import Component as _Component
from navigator_plugin_sudoku.commands import NewSudoku, SudokuCheck, SudokuHint, SudokuPencil, SudokuRedo, SudokuScores, SudokuSetup, SudokuUndo    # sudoku_window.nml:1
from navigator_plugin_sudoku.sudoku_window.grid import SudokuGrid    # sudoku_window.nml:2
from navml.commands import CloseWindow    # sudoku_window.nml:3
from navml.widgets.dialog.static_text import StaticText    # sudoku_window.nml:4
from navml.widgets.menu.menu_item import MenuItem    # sudoku_window.nml:5
from navml.widgets.menu.menu_line import MenuLine    # sudoku_window.nml:6
from navml.widgets.menu.sub_menu import SubMenu    # sudoku_window.nml:7
from navml.widgets.timer import Timer    # sudoku_window.nml:8
from navml.widgets.window import Window    # sudoku_window.nml:9

__navml_component__ = "SudokuWindow"

__all__ = ["SudokuWindow"]


class SudokuWindow(Window, _Component):
    """≡ > Sudoku: the grid, the difficulty and time over it, a line under it

    for the notes of the cell at the cursor, a hint, or the end.  One at a
    time; a game left unfinished comes back with the window.
    """

    #: The document this class was generated from.
    __navml_source__ = "sudoku_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # sudoku_window.nml:22
        'escape': CloseWindow,    # sudoku_window.nml:23
        'f2': NewSudoku,    # sudoku_window.nml:24
        'f3': SudokuHint,    # sudoku_window.nml:25
        'f4': SudokuScores,    # sudoku_window.nml:26
        'f5': SudokuSetup,    # sudoku_window.nml:27
        'f6': SudokuCheck,    # sudoku_window.nml:28
        'ctrl+z': SudokuUndo,    # sudoku_window.nml:29
        'alt+backspace': SudokuUndo,    # sudoku_window.nml:30
        'ctrl+y': SudokuRedo,    # sudoku_window.nml:31
        'insert': SudokuPencil,    # sudoku_window.nml:32
        'p': SudokuPencil,    # sudoku_window.nml:33
    }

    #: Ids, annotated so the hand-written half completes them.
    info: StaticText    # sudoku_window.nml:50
    grid: SudokuGrid    # sudoku_window.nml:59
    said: StaticText    # sudoku_window.nml:65
    game_menu: SubMenu    # sudoku_window.nml:75
    clock: Timer    # sudoku_window.nml:91

    #: The commands this component handles.
    async def on_new_sudoku(self, event: _Any) -> bool:    # sudoku_window.nml:36
        """``NewSudoku``."""
        self.spawn(self.new_game())
        return True

    async def on_sudoku_hint(self, event: _Any) -> bool:    # sudoku_window.nml:37
        """``SudokuHint``."""
        self.hint()
        return True

    async def on_sudoku_check(self, event: _Any) -> bool:    # sudoku_window.nml:38
        """``SudokuCheck``."""
        self.check()
        return True

    async def on_sudoku_undo(self, event: _Any) -> bool:    # sudoku_window.nml:39
        """``SudokuUndo``."""
        self.undo()
        return True

    async def on_sudoku_redo(self, event: _Any) -> bool:    # sudoku_window.nml:40
        """``SudokuRedo``."""
        self.redo()
        return True

    async def on_sudoku_pencil(self, event: _Any) -> bool:    # sudoku_window.nml:41
        """``SudokuPencil``."""
        self.toggle_pencil()
        return True

    async def on_sudoku_scores(self, event: _Any) -> bool:    # sudoku_window.nml:42
        """``SudokuScores``."""
        self.spawn(self.show_scores())
        return True

    async def on_sudoku_setup(self, event: _Any) -> bool:    # sudoku_window.nml:43
        """``SudokuSetup``."""
        self.spawn(self.setup())
        return True

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.info = StaticText(parent=self)    # sudoku_window.nml:49
        self.grid = SudokuGrid(parent=self)    # sudoku_window.nml:58
        self.said = StaticText(parent=self)    # sudoku_window.nml:64
        self.game_menu = SubMenu(parent=self)    # sudoku_window.nml:74
        _w1 = MenuItem(parent=self.game_menu)    # sudoku_window.nml:76
        _w2 = MenuItem(parent=self.game_menu)    # sudoku_window.nml:77
        _w3 = MenuItem(parent=self.game_menu)    # sudoku_window.nml:78
        _w4 = MenuLine(parent=self.game_menu)    # sudoku_window.nml:79
        _w5 = MenuItem(parent=self.game_menu)    # sudoku_window.nml:80
        _w6 = MenuItem(parent=self.game_menu)    # sudoku_window.nml:81
        _w7 = MenuItem(parent=self.game_menu)    # sudoku_window.nml:82
        _w8 = MenuLine(parent=self.game_menu)    # sudoku_window.nml:83
        _w9 = MenuItem(parent=self.game_menu)    # sudoku_window.nml:84
        _w10 = MenuItem(parent=self.game_menu)    # sudoku_window.nml:85
        _w11 = MenuLine(parent=self.game_menu)    # sudoku_window.nml:86
        _w12 = MenuItem(parent=self.game_menu)    # sudoku_window.nml:87
        self.clock = Timer(parent=self)    # sudoku_window.nml:90

        self.title = _bind(lambda _o: _tr('Sudoku'), yielding=True)    # sudoku_window.nml:15
        self.help_topic = 'plugin_sudoku/README.md'    # sudoku_window.nml:16
        self.zoomable = False    # sudoku_window.nml:17
        self.resizable = False    # sudoku_window.nml:18
        self.width = 41    # sudoku_window.nml:19
        self.height = 18    # sudoku_window.nml:20
        self.local_menu = _bind(lambda _o: self.game_menu)    # sudoku_window.nml:45
        self.first_focus = _bind(lambda _o: self.grid)    # sudoku_window.nml:46

        self.info.wrap = False    # sudoku_window.nml:51
        self.info.height = 1    # sudoku_window.nml:52
        self.info.x = 2    # sudoku_window.nml:54
        self.info.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # sudoku_window.nml:55
        self.info.y = 1    # sudoku_window.nml:56

        self.grid.x = 5    # sudoku_window.nml:60
        self.grid.y = 3    # sudoku_window.nml:61

        self.said.wrap = False    # sudoku_window.nml:66
        self.said.align = 'center'    # sudoku_window.nml:67
        self.said.height = 1    # sudoku_window.nml:68
        self.said.x = 2    # sudoku_window.nml:70
        self.said.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # sudoku_window.nml:71
        self.said.y = _bind(    # sudoku_window.nml:72
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )

        self.game_menu.text = _bind(lambda _o: _tr('~G~ame'), yielding=True)    # sudoku_window.nml:74
        self.game_menu.after = 'File'    # sudoku_window.nml:74

        _w1.text = _bind(lambda _o: _tr('~N~ew puzzle'), yielding=True)    # sudoku_window.nml:76
        _w1.command = NewSudoku    # sudoku_window.nml:76
        _w1.key = 'F2'    # sudoku_window.nml:76

        _w2.text = _bind(lambda _o: _tr('~H~int'), yielding=True)    # sudoku_window.nml:77
        _w2.command = SudokuHint    # sudoku_window.nml:77
        _w2.key = 'F3'    # sudoku_window.nml:77

        _w3.text = _bind(lambda _o: _tr('Chec~k~'), yielding=True)    # sudoku_window.nml:78
        _w3.command = SudokuCheck    # sudoku_window.nml:78
        _w3.key = 'F6'    # sudoku_window.nml:78

        _w5.text = _bind(lambda _o: _tr('~U~ndo move'), yielding=True)    # sudoku_window.nml:80
        _w5.command = SudokuUndo    # sudoku_window.nml:80
        _w5.key = 'Ctrl-Z'    # sudoku_window.nml:80

        _w6.text = _bind(lambda _o: _tr('~R~edo'), yielding=True)    # sudoku_window.nml:81
        _w6.command = SudokuRedo    # sudoku_window.nml:81
        _w6.key = 'Ctrl-Y'    # sudoku_window.nml:81

        _w7.text = _bind(lambda _o: _tr('~P~encil mode'), yielding=True)    # sudoku_window.nml:82
        _w7.command = SudokuPencil    # sudoku_window.nml:82
        _w7.key = 'Ins'    # sudoku_window.nml:82

        _w9.text = _bind(lambda _o: _tr('~B~est times'), yielding=True)    # sudoku_window.nml:84
        _w9.command = SudokuScores    # sudoku_window.nml:84
        _w9.key = 'F4'    # sudoku_window.nml:84

        _w10.text = _bind(lambda _o: _tr('~S~etup'), yielding=True)    # sudoku_window.nml:85
        _w10.command = SudokuSetup    # sudoku_window.nml:85
        _w10.key = 'F5'    # sudoku_window.nml:85

        _w12.text = _bind(lambda _o: _tr('~C~lose'), yielding=True)    # sudoku_window.nml:87
        _w12.command = CloseWindow    # sudoku_window.nml:87

        self.clock.interval = 1000    # sudoku_window.nml:92

        async def _on_timer(event):    # sudoku_window.nml:93
            self.tick()
            return True
        self.clock.on_timer = _on_timer

        self._navml_built(__class__)
