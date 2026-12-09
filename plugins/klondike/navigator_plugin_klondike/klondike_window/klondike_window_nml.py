# navml: generated
"""Generated from ``klondike_window.nml``.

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
from navigator_plugin_klondike.commands import KlondikeFinish, KlondikeRecordShow, KlondikeSetup, KlondikeUndo, NewKlondike    # klondike_window.nml:1
from navigator_plugin_klondike.klondike_window.table import KlondikeTable    # klondike_window.nml:2
from navml.commands import CloseWindow    # klondike_window.nml:3
from navml.widgets.dialog.static_text import StaticText    # klondike_window.nml:4
from navml.widgets.menu.menu_item import MenuItem    # klondike_window.nml:5
from navml.widgets.menu.menu_line import MenuLine    # klondike_window.nml:6
from navml.widgets.menu.sub_menu import SubMenu    # klondike_window.nml:7
from navml.widgets.timer import Timer    # klondike_window.nml:8
from navml.widgets.window import Window    # klondike_window.nml:9

__navml_component__ = "KlondikeWindow"

__all__ = ["KlondikeWindow"]


class KlondikeWindow(Window, _Component):
    """≡ > Klondike solitaire: the table, the moves and time over it, a line

    under it for what can be done next.  One at a time.
    """

    #: The document this class was generated from.
    __navml_source__ = "klondike_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # klondike_window.nml:21
        'escape': CloseWindow,    # klondike_window.nml:22
        'f2': NewKlondike,    # klondike_window.nml:23
        'f3': KlondikeFinish,    # klondike_window.nml:24
        'f4': KlondikeRecordShow,    # klondike_window.nml:25
        'f5': KlondikeSetup,    # klondike_window.nml:26
        'ctrl+z': KlondikeUndo,    # klondike_window.nml:27
        'alt+backspace': KlondikeUndo,    # klondike_window.nml:28
    }

    #: Ids, annotated so the hand-written half completes them.
    info: StaticText    # klondike_window.nml:42
    table: KlondikeTable    # klondike_window.nml:51
    said: StaticText    # klondike_window.nml:57
    game_menu: SubMenu    # klondike_window.nml:67
    clock: Timer    # klondike_window.nml:79

    #: The commands this component handles.
    async def on_new_klondike(self, event: _Any) -> bool:    # klondike_window.nml:31
        """``NewKlondike``."""
        self.new_game()
        return True

    async def on_klondike_finish(self, event: _Any) -> bool:    # klondike_window.nml:32
        """``KlondikeFinish``."""
        self.finish()
        return True

    async def on_klondike_undo(self, event: _Any) -> bool:    # klondike_window.nml:33
        """``KlondikeUndo``."""
        self.undo()
        return True

    async def on_klondike_record_show(self, event: _Any) -> bool:    # klondike_window.nml:34
        """``KlondikeRecordShow``."""
        self.spawn(self.show_record())
        return True

    async def on_klondike_setup(self, event: _Any) -> bool:    # klondike_window.nml:35
        """``KlondikeSetup``."""
        self.spawn(self.setup())
        return True

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.info = StaticText(parent=self)    # klondike_window.nml:41
        self.table = KlondikeTable(parent=self)    # klondike_window.nml:50
        self.said = StaticText(parent=self)    # klondike_window.nml:56
        self.game_menu = SubMenu(parent=self)    # klondike_window.nml:66
        _w1 = MenuItem(parent=self.game_menu)    # klondike_window.nml:68
        _w2 = MenuItem(parent=self.game_menu)    # klondike_window.nml:69
        _w3 = MenuItem(parent=self.game_menu)    # klondike_window.nml:70
        _w4 = MenuLine(parent=self.game_menu)    # klondike_window.nml:71
        _w5 = MenuItem(parent=self.game_menu)    # klondike_window.nml:72
        _w6 = MenuItem(parent=self.game_menu)    # klondike_window.nml:73
        _w7 = MenuLine(parent=self.game_menu)    # klondike_window.nml:74
        _w8 = MenuItem(parent=self.game_menu)    # klondike_window.nml:75
        self.clock = Timer(parent=self)    # klondike_window.nml:78

        self.title = _bind(lambda _o: _tr('Klondike'), yielding=True)    # klondike_window.nml:14
        self.help_topic = 'plugin_klondike/README.md'    # klondike_window.nml:15
        self.zoomable = False    # klondike_window.nml:16
        self.resizable = False    # klondike_window.nml:17
        self.width = 61    # klondike_window.nml:18
        self.height = 21    # klondike_window.nml:19
        self.local_menu = _bind(lambda _o: self.game_menu)    # klondike_window.nml:37
        self.first_focus = _bind(lambda _o: self.table)    # klondike_window.nml:38

        self.info.wrap = False    # klondike_window.nml:43
        self.info.height = 1    # klondike_window.nml:44
        self.info.x = 2    # klondike_window.nml:46
        self.info.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # klondike_window.nml:47
        self.info.y = 1    # klondike_window.nml:48

        self.table.x = 4    # klondike_window.nml:52
        self.table.y = 2    # klondike_window.nml:53

        self.said.wrap = False    # klondike_window.nml:58
        self.said.align = 'center'    # klondike_window.nml:59
        self.said.height = 1    # klondike_window.nml:60
        self.said.x = 2    # klondike_window.nml:62
        self.said.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # klondike_window.nml:63
        self.said.y = _bind(    # klondike_window.nml:64
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )

        self.game_menu.text = _bind(lambda _o: _tr('~G~ame'), yielding=True)    # klondike_window.nml:66
        self.game_menu.after = 'File'    # klondike_window.nml:66

        _w1.text = _bind(lambda _o: _tr('~N~ew deal'), yielding=True)    # klondike_window.nml:68
        _w1.command = NewKlondike    # klondike_window.nml:68
        _w1.key = 'F2'    # klondike_window.nml:68

        _w2.text = _bind(lambda _o: _tr('~P~lay off the rest'), yielding=True)    # klondike_window.nml:69
        _w2.command = KlondikeFinish    # klondike_window.nml:69
        _w2.key = 'F3'    # klondike_window.nml:69

        _w3.text = _bind(lambda _o: _tr('~U~ndo move'), yielding=True)    # klondike_window.nml:70
        _w3.command = KlondikeUndo    # klondike_window.nml:70
        _w3.key = 'Ctrl-Z'    # klondike_window.nml:70

        _w5.text = _bind(lambda _o: _tr('~R~ecord'), yielding=True)    # klondike_window.nml:72
        _w5.command = KlondikeRecordShow    # klondike_window.nml:72
        _w5.key = 'F4'    # klondike_window.nml:72

        _w6.text = _bind(lambda _o: _tr('~S~etup'), yielding=True)    # klondike_window.nml:73
        _w6.command = KlondikeSetup    # klondike_window.nml:73
        _w6.key = 'F5'    # klondike_window.nml:73

        _w8.text = _bind(lambda _o: _tr('~C~lose'), yielding=True)    # klondike_window.nml:75
        _w8.command = CloseWindow    # klondike_window.nml:75

        self.clock.interval = 1000    # klondike_window.nml:80

        async def _on_timer(event):    # klondike_window.nml:81
            self.tick()
            return True
        self.clock.on_timer = _on_timer

        self._navml_built(__class__)
