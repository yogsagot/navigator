# navml: generated
"""Generated from ``checksum_progress.nml``.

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
from navml.widgets.dialog.dialog import Dialog    # checksum_progress.nml:1
from navml.widgets.dialog.static_text import StaticText    # checksum_progress.nml:2
from navml.widgets.progress_bar import ProgressBar    # checksum_progress.nml:3
from navml.widgets.spinner import Spinner    # checksum_progress.nml:4

__navml_component__ = "ChecksumProgress"

__all__ = ["ChecksumProgress"]


class ChecksumProgress(Dialog, _Component):
    """Files being hashed, by File > Encoding > Checksums' Calculate and Verify.  Not DN's

    (a departure, as the feature is): the file being read, a gauge over the
    bytes of them all, how many are done, and *Cancel*, which says what Esc does.
    """

    #: The document this class was generated from.
    __navml_source__ = "checksum_progress.nml"

    #: The file being read.
    current: str = _reactive('')    # checksum_progress.nml:18

    #: The bytes of them all read so far.
    position: int = _reactive(0)    # checksum_progress.nml:20

    #: The bytes of them all.
    total: int = _reactive(0)    # checksum_progress.nml:22

    #: How many files are done.
    files_done: int = _reactive(0)    # checksum_progress.nml:24

    #: How many files there are.
    files_total: int = _reactive(0)    # checksum_progress.nml:26

    #: Ids, annotated so the hand-written half completes them.
    spinner: Spinner    # checksum_progress.nml:29
    current_row: StaticText    # checksum_progress.nml:36
    bar: ProgressBar    # checksum_progress.nml:46
    count_row: StaticText    # checksum_progress.nml:55

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.spinner = Spinner(parent=self)    # checksum_progress.nml:28
        self.current_row = StaticText(parent=self)    # checksum_progress.nml:35
        self.bar = ProgressBar(parent=self)    # checksum_progress.nml:45
        self.count_row = StaticText(parent=self)    # checksum_progress.nml:54

        self.modal_width = _bind(    # checksum_progress.nml:10
            lambda _o: min(64, _o.parent.width) if _o.parent is not None else 64
        )
        self.modal_height = 10    # checksum_progress.nml:11
        self.title = _bind(lambda _o: _tr('Checksums'), yielding=True)    # checksum_progress.nml:12
        self.help_topic = 'file-operations.md#checksums'    # checksum_progress.nml:13
        self.buttons = 'ok'    # checksum_progress.nml:14
        self.closable = False    # checksum_progress.nml:15

        self.spinner.x = 2    # checksum_progress.nml:30
        self.spinner.y = 1    # checksum_progress.nml:31
        self.spinner.width = 1    # checksum_progress.nml:32
        self.spinner.height = 1    # checksum_progress.nml:33

        self.current_row.y = 1    # checksum_progress.nml:37
        self.current_row.wrap = False    # checksum_progress.nml:41
        self.current_row.text = _bind(lambda _o: self.fit(self.current))    # checksum_progress.nml:42
        self.current_row.tooltip = _bind(lambda _o: self.whole(self.current))    # checksum_progress.nml:43
        self.current_row.x = 4    # checksum_progress.nml:39
        self.current_row.width = _bind(lambda _o: max(0, _o.parent.width - 6))    # checksum_progress.nml:40

        self.bar.y = 3    # checksum_progress.nml:47
        self.bar.value = _bind(lambda _o: self.position)    # checksum_progress.nml:51
        self.bar.total = _bind(lambda _o: self.total)    # checksum_progress.nml:52
        self.bar.x = 2    # checksum_progress.nml:49
        self.bar.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # checksum_progress.nml:50

        self.count_row.y = 4    # checksum_progress.nml:56
        self.count_row.align = 'center'    # checksum_progress.nml:60
        self.count_row.text = _bind(    # checksum_progress.nml:61
            lambda _o: self.counted(self.files_done, self.files_total, self.bar.percent)
        )
        self.count_row.x = 2    # checksum_progress.nml:58
        self.count_row.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # checksum_progress.nml:59

        self._navml_built(__class__)
