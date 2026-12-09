# navml: generated
"""Generated from ``player_window.nml``.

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
from navigator_plugin_player.commands import PlayerAdd, PlayerBack, PlayerForward, PlayerLouder, PlayerNext, PlayerPause, PlayerPrevious, PlayerQuieter, PlayerRemove, StopPlayback    # player_window.nml:1
from navigator_plugin_player.queue_list import QueueList    # player_window.nml:2
from navml.commands import CloseWindow    # player_window.nml:3
from navml.widgets.dialog.static_text import StaticText    # player_window.nml:4
from navml.widgets.menu.menu_item import MenuItem    # player_window.nml:5
from navml.widgets.menu.menu_line import MenuLine    # player_window.nml:6
from navml.widgets.menu.sub_menu import SubMenu    # player_window.nml:7
from navml.widgets.timer import Timer    # player_window.nml:8
from navml.widgets.window import Window    # player_window.nml:9

__navml_component__ = "PlayerWindow"

__all__ = ["PlayerWindow"]


class PlayerWindow(Window, _Component):
    """Utilities > Play queue > Show player: mpv's queue, what plays and where it

    is.  Closing the window leaves the music playing; *Stop* stops it.
    """

    #: The document this class was generated from.
    __navml_source__ = "player_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # player_window.nml:19
        'escape': CloseWindow,    # player_window.nml:20
        'space': PlayerPause,    # player_window.nml:21
        'ctrl+right': PlayerNext,    # player_window.nml:22
        'ctrl+left': PlayerPrevious,    # player_window.nml:23
        'right': PlayerForward,    # player_window.nml:24
        'left': PlayerBack,    # player_window.nml:25
        'kp_plus': PlayerLouder,    # player_window.nml:26
        'kp_minus': PlayerQuieter,    # player_window.nml:27
        'delete': PlayerRemove,    # player_window.nml:28
        'insert': PlayerAdd,    # player_window.nml:29
    }

    #: Ids, annotated so the hand-written half completes them.
    playing: StaticText    # player_window.nml:46
    position: StaticText    # player_window.nml:55
    queue: QueueList    # player_window.nml:64
    player_menu: SubMenu    # player_window.nml:73
    ticker: Timer    # player_window.nml:91

    #: The commands this component handles.
    async def on_player_pause(self, event: _Any) -> bool:    # player_window.nml:32
        """``PlayerPause``."""
        self.spawn(self.send('cycle', 'pause'))
        return True

    async def on_player_next(self, event: _Any) -> bool:    # player_window.nml:33
        """``PlayerNext``."""
        self.spawn(self.send('playlist-next', 'force'))
        return True

    async def on_player_previous(self, event: _Any) -> bool:    # player_window.nml:34
        """``PlayerPrevious``."""
        self.spawn(self.send('playlist-prev', 'force'))
        return True

    async def on_player_forward(self, event: _Any) -> bool:    # player_window.nml:35
        """``PlayerForward``."""
        self.spawn(self.send('seek', self.step, 'relative'))
        return True

    async def on_player_back(self, event: _Any) -> bool:    # player_window.nml:36
        """``PlayerBack``."""
        self.spawn(self.send('seek', -self.step, 'relative'))
        return True

    async def on_player_louder(self, event: _Any) -> bool:    # player_window.nml:37
        """``PlayerLouder``."""
        self.spawn(self.send('add', 'volume', 5))
        return True

    async def on_player_quieter(self, event: _Any) -> bool:    # player_window.nml:38
        """``PlayerQuieter``."""
        self.spawn(self.send('add', 'volume', -5))
        return True

    async def on_player_remove(self, event: _Any) -> bool:    # player_window.nml:39
        """``PlayerRemove``."""
        self.spawn(self.remove())
        return True

    async def on_player_add(self, event: _Any) -> bool:    # player_window.nml:40
        """``PlayerAdd``."""
        self.spawn(self.add_selection())
        return True

    async def on_stop_playback(self, event: _Any) -> bool:    # player_window.nml:41
        """``StopPlayback``."""
        self.spawn(self.send('stop'))
        return True

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.playing = StaticText(parent=self)    # player_window.nml:45
        self.position = StaticText(parent=self)    # player_window.nml:54
        self.queue = QueueList(parent=self)    # player_window.nml:63
        self.player_menu = SubMenu(parent=self)    # player_window.nml:72
        _w1 = MenuItem(parent=self.player_menu)    # player_window.nml:74
        _w2 = MenuItem(parent=self.player_menu)    # player_window.nml:75
        _w3 = MenuItem(parent=self.player_menu)    # player_window.nml:76
        _w4 = MenuItem(parent=self.player_menu)    # player_window.nml:77
        _w5 = MenuItem(parent=self.player_menu)    # player_window.nml:78
        _w6 = MenuLine(parent=self.player_menu)    # player_window.nml:79
        _w7 = MenuItem(parent=self.player_menu)    # player_window.nml:80
        _w8 = MenuItem(parent=self.player_menu)    # player_window.nml:81
        _w9 = MenuLine(parent=self.player_menu)    # player_window.nml:82
        _w10 = MenuItem(parent=self.player_menu)    # player_window.nml:83
        _w11 = MenuItem(parent=self.player_menu)    # player_window.nml:84
        _w12 = MenuItem(parent=self.player_menu)    # player_window.nml:85
        _w13 = MenuLine(parent=self.player_menu)    # player_window.nml:86
        _w14 = MenuItem(parent=self.player_menu)    # player_window.nml:87
        self.ticker = Timer(parent=self)    # player_window.nml:90

        self.help_topic = 'plugin_player/README.md#the-player'    # player_window.nml:14
        self.title = _bind(lambda _o: _tr('Player'), yielding=True)    # player_window.nml:15
        self.min_width = 40    # player_window.nml:16
        self.min_height = 8    # player_window.nml:17
        self.first_focus = _bind(lambda _o: self.queue)    # player_window.nml:43

        self.playing.wrap = False    # player_window.nml:47
        self.playing.height = 1    # player_window.nml:48
        self.playing.x = 2    # player_window.nml:50
        self.playing.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # player_window.nml:51
        self.playing.y = 1    # player_window.nml:52

        self.position.wrap = False    # player_window.nml:56
        self.position.height = 1    # player_window.nml:57
        self.position.x = 2    # player_window.nml:59
        self.position.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # player_window.nml:60
        self.position.y = 2    # player_window.nml:61

        self.queue.framed = False    # player_window.nml:65
        self.queue.x = 1    # player_window.nml:67
        self.queue.width = _bind(lambda _o: max(0, _o.parent.width - 1))    # player_window.nml:68
        self.queue.y = 4    # player_window.nml:69
        self.queue.height = _bind(lambda _o: max(0, _o.parent.height - 5))    # player_window.nml:70

        self.player_menu.text = _bind(    # player_window.nml:72
            lambda _o: _tr('~P~layer'),
            yielding=True,
        )
        self.player_menu.after = 'File'    # player_window.nml:72

        _w1.text = _bind(lambda _o: _tr('~P~ause or play'), yielding=True)    # player_window.nml:74
        _w1.command = PlayerPause    # player_window.nml:74
        _w1.key = 'Space'    # player_window.nml:74

        _w2.text = _bind(lambda _o: _tr('~N~ext track'), yielding=True)    # player_window.nml:75
        _w2.command = PlayerNext    # player_window.nml:75
        _w2.key = 'Ctrl-Right'    # player_window.nml:75

        _w3.text = _bind(lambda _o: _tr('P~r~evious track'), yielding=True)    # player_window.nml:76
        _w3.command = PlayerPrevious    # player_window.nml:76
        _w3.key = 'Ctrl-Left'    # player_window.nml:76

        _w4.text = _bind(lambda _o: _tr('~F~orward'), yielding=True)    # player_window.nml:77
        _w4.command = PlayerForward    # player_window.nml:77
        _w4.key = 'Right'    # player_window.nml:77

        _w5.text = _bind(lambda _o: _tr('~B~ack'), yielding=True)    # player_window.nml:78
        _w5.command = PlayerBack    # player_window.nml:78
        _w5.key = 'Left'    # player_window.nml:78

        _w7.text = _bind(lambda _o: _tr('Volume ~u~p'), yielding=True)    # player_window.nml:80
        _w7.command = PlayerLouder    # player_window.nml:80
        _w7.key = 'Gray +'    # player_window.nml:80

        _w8.text = _bind(lambda _o: _tr('Volume ~d~own'), yielding=True)    # player_window.nml:81
        _w8.command = PlayerQuieter    # player_window.nml:81
        _w8.key = 'Gray -'    # player_window.nml:81

        _w10.text = _bind(    # player_window.nml:83
            lambda _o: _tr("~A~dd the panel's selection"),
            yielding=True,
        )
        _w10.command = PlayerAdd    # player_window.nml:83
        _w10.key = 'Ins'    # player_window.nml:83

        _w11.text = _bind(lambda _o: _tr('R~e~move from queue'), yielding=True)    # player_window.nml:84
        _w11.command = PlayerRemove    # player_window.nml:84
        _w11.key = 'Del'    # player_window.nml:84

        _w12.text = _bind(lambda _o: _tr('~S~top'), yielding=True)    # player_window.nml:85
        _w12.command = StopPlayback    # player_window.nml:85

        _w14.text = _bind(lambda _o: _tr('~C~lose'), yielding=True)    # player_window.nml:87
        _w14.command = CloseWindow    # player_window.nml:87

        self.ticker.interval = 500    # player_window.nml:92

        async def _on_timer(event):    # player_window.nml:93
            self.refresh()
            return True
        self.ticker.on_timer = _on_timer

        self._navml_built(__class__)
