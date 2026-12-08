# navml: generated
"""Generated from ``find_progress.nml``.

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
from navml.widgets.dialog.dialog import Dialog    # find_progress.nml:1
from navml.widgets.dialog.static_text import StaticText    # find_progress.nml:2

__navml_component__ = "FindProgress"

__all__ = ["FindProgress"]


class FindProgress(Dialog, _Component):
    """A search under way: the ``TWhileView`` ``FindFile`` put on the desktop,

    titled ``dlDBViewSearch`` -- the directory being looked in, and how many
    have been found (``dlFilesFound``).  Its *Stop* (DN's ``dlStop``) asks
    *Cancel search?* before anything stops, as ``dlQueryCancelSearch`` did.
    """

    #: The document this class was generated from.
    __navml_source__ = "find_progress.nml"

    #: The directory being looked in.
    directory: str = _reactive('')    # find_progress.nml:17

    #: How many files have been found so far.
    count: int = _reactive(0)    # find_progress.nml:19

    #: Ids, annotated so the hand-written half completes them.
    directory_row: StaticText    # find_progress.nml:22
    count_row: StaticText    # find_progress.nml:31

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.directory_row = StaticText(parent=self)    # find_progress.nml:21
        self.count_row = StaticText(parent=self)    # find_progress.nml:30

        self.modal_width = 56    # find_progress.nml:9
        self.modal_height = 8    # find_progress.nml:10
        self.title = _bind(lambda _o: _tr('Search'), yielding=True)    # find_progress.nml:11
        self.help_topic = 'panels.md#find-file'    # find_progress.nml:12
        self.buttons = 'ok'    # find_progress.nml:13
        self.closable = False    # find_progress.nml:14

        self.directory_row.y = 1    # find_progress.nml:23
        self.directory_row.align = 'center'    # find_progress.nml:27
        self.directory_row.text = _bind(lambda _o: self.fit(self.directory))    # find_progress.nml:28
        self.directory_row.x = 2    # find_progress.nml:25
        self.directory_row.width = _bind(    # find_progress.nml:26
            lambda _o: max(0, _o.parent.width - 4)
        )

        self.count_row.y = 2    # find_progress.nml:32
        self.count_row.align = 'center'    # find_progress.nml:36
        self.count_row.text = _bind(    # find_progress.nml:37
            lambda _o: str(self.count) + ' files found' if self.count else _tr('No files found')
        )
        self.count_row.x = 2    # find_progress.nml:34
        self.count_row.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # find_progress.nml:35

        self._navml_built(__class__)
