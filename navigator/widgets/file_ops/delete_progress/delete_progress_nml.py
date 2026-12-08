# navml: generated
"""Generated from ``delete_progress.nml``.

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
from navkit.reactive import reactive as _reactive

from navml.component import Component as _Component
from navml.widgets.dialog.dialog import Dialog    # delete_progress.nml:1
from navml.widgets.dialog.static_text import StaticText    # delete_progress.nml:2
from navml.widgets.progress_bar import ProgressBar    # delete_progress.nml:3

__navml_component__ = "DeleteProgress"

__all__ = ["DeleteProgress"]


class DeleteProgress(Dialog, _Component):
    """A delete under way: the ``TWhileView`` ``ERASER.PAS`` opened, titled *Erase*.

    DN's two lines -- ``Erasing the file`` or ``Erasing the directory``, and
    the name -- and then what DN did not have, a gauge over the entries
    counted before the first went, with its count.  One *Cancel* where DN's
    said *Stop*, which asks before it stops, as ``dlQueryAbort`` did.

    The row under the count, the speed and the time left, is a departure too,
    as in *Copy*: ``speed`` is entries a second and ``left`` seconds, each
    negative while not known (and always, under *File attributes*).
    """

    #: The document this class was generated from.
    __navml_source__ = "delete_progress.nml"

    #: Whether the watcher can let the box go: *Background* beside *Cancel*.
    background: bool = _reactive(False)    # delete_progress.nml:26

    #: The first line, what is being done: *Erasing the file*, *Moving to the Trash*...
    action: str = _reactive('')    # delete_progress.nml:28

    #: The entry in hand.
    path: str = _reactive('')    # delete_progress.nml:30

    #: The entries dealt with so far, skipped ones included.
    done: int = _reactive(0)    # delete_progress.nml:32

    #: The entries counted to erase.
    total: int = _reactive(0)    # delete_progress.nml:34

    #: Entries a second; negative while not known.
    speed = _reactive(factory=lambda: -1.0)    # delete_progress.nml:36

    #: The seconds left; negative while not known.
    left = _reactive(factory=lambda: -1.0)    # delete_progress.nml:38

    #: Ids, annotated so the hand-written half completes them.
    action_row: StaticText    # delete_progress.nml:41
    path_row: StaticText    # delete_progress.nml:50
    bar: ProgressBar    # delete_progress.nml:60
    count_row: StaticText    # delete_progress.nml:70
    pace_row: StaticText    # delete_progress.nml:79

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.action_row = StaticText(parent=self)    # delete_progress.nml:40
        self.path_row = StaticText(parent=self)    # delete_progress.nml:49
        self.bar = ProgressBar(parent=self)    # delete_progress.nml:59
        self.count_row = StaticText(parent=self)    # delete_progress.nml:69
        self.pace_row = StaticText(parent=self)    # delete_progress.nml:78

        self.modal_width = 50    # delete_progress.nml:16
        self.modal_height = 11    # delete_progress.nml:17
        self.title = _bind(lambda _o: _tr('Erase'), yielding=True)    # delete_progress.nml:18
        self.help_topic = 'file-operations.md#erase'    # delete_progress.nml:19
        self.buttons = _bind(lambda _o: 'yes-no' if self.background else 'ok')    # delete_progress.nml:22
        self.closable = False    # delete_progress.nml:23

        self.action_row.y = 1    # delete_progress.nml:42
        self.action_row.align = 'center'    # delete_progress.nml:46
        self.action_row.text = _bind(lambda _o: self.action)    # delete_progress.nml:47
        self.action_row.x = 2    # delete_progress.nml:44
        self.action_row.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # delete_progress.nml:45

        self.path_row.y = 2    # delete_progress.nml:51
        self.path_row.align = 'center'    # delete_progress.nml:55
        self.path_row.text = _bind(lambda _o: self.fit(self.path))    # delete_progress.nml:56
        self.path_row.tooltip = _bind(lambda _o: self.whole(self.path))    # delete_progress.nml:57
        self.path_row.x = 2    # delete_progress.nml:53
        self.path_row.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # delete_progress.nml:54

        self.bar.y = 4    # delete_progress.nml:61
        self.bar.value = _bind(lambda _o: self.done)    # delete_progress.nml:65
        self.bar.total = _bind(lambda _o: max(1, self.total))    # delete_progress.nml:67
        self.bar.x = 4    # delete_progress.nml:63
        self.bar.width = _bind(lambda _o: max(0, _o.parent.width - 8))    # delete_progress.nml:64

        self.count_row.y = 5    # delete_progress.nml:71
        self.count_row.align = 'center'    # delete_progress.nml:75
        self.count_row.text = _bind(    # delete_progress.nml:76
            lambda _o: self.count(self.done, self.total, self.bar.percent)
        )
        self.count_row.x = 2    # delete_progress.nml:73
        self.count_row.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # delete_progress.nml:74

        self.pace_row.y = 6    # delete_progress.nml:80
        self.pace_row.align = 'center'    # delete_progress.nml:84
        self.pace_row.text = _bind(lambda _o: self.pace(self.speed, self.left))    # delete_progress.nml:85
        self.pace_row.x = 2    # delete_progress.nml:82
        self.pace_row.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # delete_progress.nml:83

        self._navml_built(__class__)
