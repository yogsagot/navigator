# navml: generated
"""Generated from ``share_window.nml``.

Do not edit: edit the markup and rerun ``python -m navml build``.
"""

from __future__ import annotations

#: Everything the generator needs for itself is underscored, so a document may
#: import any name at all without colliding with it -- there is no reserved
#: word.  A bare ``Label:`` head is what asks for ``_Component``; markup
#: never names it.  See *Importing another component* in navml/DESIGN.md.
from typing import Any as _Any

from navkit.events import Event as _Event
from navkit.i18n import tr as _tr
from navkit.reactive import bind as _bind

from navml.component import Component as _Component
from navigator_plugin_share.commands import CopyShareUrl, StopShare    # share_window.nml:1
from navml.commands import CloseWindow    # share_window.nml:2
from navml.widgets.dialog.button import Button    # share_window.nml:3
from navml.widgets.dialog.static_text import StaticText    # share_window.nml:4
from navml.widgets.timer import Timer    # share_window.nml:5
from navml.widgets.window import Window    # share_window.nml:6

__navml_component__ = "ShareWindow"

__all__ = ["ShareWindow"]


class ShareWindow(Window, _Component):
    """Utilities > Web share: what is being shared, its address as a QR code to

    scan with a phone and as text, and how many downloads and uploads there
    have been.  A window, not a box: the user goes on working while it shares;
    closing it (or *Stop*) ends the share.
    """

    #: The document this class was generated from.
    __navml_source__ = "share_window.nml"

    #: The keys this component binds, read through key_table().
    keys = {    # share_window.nml:18
        'escape': CloseWindow,    # share_window.nml:19
        'ctrl+insert': CopyShareUrl,    # share_window.nml:20
    }

    #: Ids, annotated so the hand-written half completes them.
    qr: StaticText    # share_window.nml:30
    url: StaticText    # share_window.nml:42
    copy_button: Button    # share_window.nml:52
    stop_button: Button    # share_window.nml:62
    ticker: Timer    # share_window.nml:74

    #: The commands this component handles.
    async def on_copy_share_url(self, event: _Any) -> bool:    # share_window.nml:23
        """``CopyShareUrl``."""
        self.copy_url()
        return True

    async def on_stop_share(self, event: _Any) -> bool:    # share_window.nml:24
        """``StopShare``."""
        self.request_close()
        return True

    # One stub per (id, emitted event), each wired in ``__init__``
    # below.  They return False, so a component that overrides none
    # of them is exactly a component that never mentioned them: the
    # event carries on up to whatever the document's own handler
    # does with it.  The hand-written half is the *derived* class,
    # so its override wins over the stub without either half naming
    # the other.

    async def on_copy_button_click(self, event: _Event) -> bool:    # share_window.nml:52
        """``copy_button`` raised an event whose handler is ``on_click``."""
        return False

    async def on_stop_button_click(self, event: _Event) -> bool:    # share_window.nml:62
        """``stop_button`` raised an event whose handler is ``on_click``."""
        return False

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.qr = StaticText(parent=self)    # share_window.nml:29
        self.url = StaticText(parent=self)    # share_window.nml:41
        self.copy_button = Button(parent=self)    # share_window.nml:51
        self.stop_button = Button(parent=self)    # share_window.nml:61
        self.ticker = Timer(parent=self)    # share_window.nml:73

        self.help_topic = 'plugin_share/README.md#sharing'    # share_window.nml:13
        self.title = _bind(lambda _o: _tr('Web Share'), yielding=True)    # share_window.nml:14
        self.min_width = 44    # share_window.nml:15
        self.min_height = 10    # share_window.nml:16

        self.qr.name = 'qr'    # share_window.nml:31
        self.qr.wrap = False    # share_window.nml:32
        self.qr.align = 'center'    # share_window.nml:33
        self.qr.x = 1    # share_window.nml:35
        self.qr.width = _bind(lambda _o: max(0, _o.parent.width - 2))    # share_window.nml:36
        self.qr.y = 1    # share_window.nml:37
        self.qr.height = _bind(lambda _o: max(0, _o.parent.height - 4))    # share_window.nml:38

        self.url.wrap = False    # share_window.nml:43
        self.url.align = 'center'    # share_window.nml:44
        self.url.height = 1    # share_window.nml:45
        self.url.x = 2    # share_window.nml:47
        self.url.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # share_window.nml:48
        self.url.y = _bind(lambda _o: max(0, _o.parent.height - 3 - _o.height))    # share_window.nml:49

        self.copy_button.text = _bind(    # share_window.nml:53
            lambda _o: _tr('~C~opy address'),
            yielding=True,
        )
        self.copy_button.width = 18    # share_window.nml:54
        self.copy_button.height = 2    # share_window.nml:55
        self.copy_button.command = CopyShareUrl    # share_window.nml:59
        self.copy_button.x = _bind(    # share_window.nml:57
            lambda _o: max(0, self.stop_button.x - 1 - _o.width)
        )
        self.copy_button.y = _bind(    # share_window.nml:58
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )
        self.copy_button.on_click = self.on_copy_button_click    # share_window.nml:52

        self.stop_button.text = _bind(    # share_window.nml:63
            lambda _o: _tr('~S~top sharing'),
            yielding=True,
        )
        self.stop_button.default = True    # share_window.nml:64
        self.stop_button.width = 17    # share_window.nml:65
        self.stop_button.height = 2    # share_window.nml:66
        self.stop_button.command = StopShare    # share_window.nml:70
        self.stop_button.x = _bind(    # share_window.nml:68
            lambda _o: max(0, _o.parent.width - 2 - _o.width)
        )
        self.stop_button.y = _bind(    # share_window.nml:69
            lambda _o: max(0, _o.parent.height - 1 - _o.height)
        )
        self.stop_button.on_click = self.on_stop_button_click    # share_window.nml:62

        self.ticker.interval = 1000    # share_window.nml:75

        async def _on_timer(event):    # share_window.nml:76
            self.refresh()
            return True
        self.ticker.on_timer = _on_timer

        self._navml_built(__class__)
