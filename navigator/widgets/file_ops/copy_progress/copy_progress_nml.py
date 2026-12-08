# navml: generated
"""Generated from ``copy_progress.nml``.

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
from navkit.bidi import display_width    # copy_progress.nml:1
from navml.widgets.dialog.dialog import Dialog    # copy_progress.nml:2
from navml.widgets.dialog.static_text import StaticText    # copy_progress.nml:3
from navml.widgets.progress_bar import ProgressBar    # copy_progress.nml:4

__navml_component__ = "CopyProgress"

__all__ = ["CopyProgress"]


class CopyProgress(Dialog, _Component):
    """A copy under way: the ``TWhileView`` ``FILECOPY.PAS`` opened 40 by 13 (14 here, for the speed row).

    DN's rows were the file being read and its gauge, then the file being
    written and its; a copy here reads and writes in one pass, so the rows are
    the file and where it goes, the file's gauge, and the whole copy's gauge
    with the bytes done.  DN's ``dlFC_Total``, *Total N bytes*, is on the
    bottom frame where it wrote it.  While the sources are counted the first
    row says DN's *Checking directories...* (``measuring``).  A rename reads
    *Moving FROM / to TO*, DN's three lines (``DoRename``) in two.
    One *Stop*, which asks before it stops, as ``dlQueryAbort`` did.

    The row under the total gauge, the speed and the time left, is a
    departure: DN never said how fast a copy went.  ``speed`` is bytes a
    second and ``left`` seconds, each negative while not known yet.  DN's
    own lines take it over while they have something to say (``note``):
    *File exists - skipped*, *Older file - skipped*, *Deleting source
    file...*.

    ``packing`` is a copy into an archive being written at the end
    (``ArchiveDrive.finish``), which DN's archivers did with their own
    output: the rows say *Packing* the member *into* the archive, and the
    gauges count the packing.
    """

    #: The document this class was generated from.
    __navml_source__ = "copy_progress.nml"

    #: Whether the watcher can let the box go: *Background* beside *Stop*.
    background: bool = _reactive(False)    # copy_progress.nml:39

    #: Whether this is a rename/move rather than a copy.
    move: bool = _reactive(False)    # copy_progress.nml:41

    #: Whether this is the packing of an archive being written.
    packing: bool = _reactive(False)    # copy_progress.nml:43

    #: The file being copied.
    source: str = _reactive('')    # copy_progress.nml:45

    #: Where it goes.
    dest: str = _reactive('')    # copy_progress.nml:47

    #: The bytes of this file copied so far.
    file_done: int = _reactive(0)    # copy_progress.nml:49

    #: This file's size in bytes.
    file_bytes: int = _reactive(0)    # copy_progress.nml:51

    #: The bytes of the whole copy done so far.
    done: int = _reactive(0)    # copy_progress.nml:53

    #: The whole copy's size in bytes.
    total: int = _reactive(0)    # copy_progress.nml:55

    #: Bytes a second; negative while not known yet.
    speed = _reactive(factory=lambda: -1.0)    # copy_progress.nml:57

    #: Whether the sources are still being counted: *Checking directories...*.
    measuring: bool = _reactive(False)    # copy_progress.nml:59

    #: DN's line of the moment (*File exists - skipped*...), shown over the speed; empty for none.
    note: str = _reactive('')    # copy_progress.nml:61

    #: The seconds left; negative while not known yet.
    left = _reactive(factory=lambda: -1.0)    # copy_progress.nml:63

    #: Ids, annotated so the hand-written half completes them.
    source_row: StaticText    # copy_progress.nml:66
    dest_row: StaticText    # copy_progress.nml:75
    file_bar: ProgressBar    # copy_progress.nml:85
    file_count: StaticText    # copy_progress.nml:94
    total_bar: ProgressBar    # copy_progress.nml:103
    total_count: StaticText    # copy_progress.nml:112
    pace_row: StaticText    # copy_progress.nml:121
    frame_total: StaticText    # copy_progress.nml:131

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.source_row = StaticText(parent=self)    # copy_progress.nml:65
        self.dest_row = StaticText(parent=self)    # copy_progress.nml:74
        self.file_bar = ProgressBar(parent=self)    # copy_progress.nml:84
        self.file_count = StaticText(parent=self)    # copy_progress.nml:93
        self.total_bar = ProgressBar(parent=self)    # copy_progress.nml:102
        self.total_count = StaticText(parent=self)    # copy_progress.nml:111
        self.pace_row = StaticText(parent=self)    # copy_progress.nml:120
        self.frame_total = StaticText(parent=self)    # copy_progress.nml:130

        self.modal_width = 60    # copy_progress.nml:29
        self.modal_height = 14    # copy_progress.nml:30
        self.title = _bind(    # copy_progress.nml:31
            lambda _o: _tr('Rename/move') if self.move else _tr('Copy'),
            yielding=True,
        )
        self.help_topic = 'file-operations.md#while-it-runs'    # copy_progress.nml:32
        self.buttons = _bind(lambda _o: 'yes-no' if self.background else 'ok')    # copy_progress.nml:35
        self.closable = False    # copy_progress.nml:36

        self.source_row.y = 1    # copy_progress.nml:67
        self.source_row.text = _bind(    # copy_progress.nml:71
            lambda _o: self.checking() if self.measuring else self.fit(' Packing ' if self.packing else ' Moving ' if self.move else ' Copying ', self.source)
        )
        self.source_row.tooltip = _bind(    # copy_progress.nml:72
            lambda _o: self.whole(' Packing ' if self.packing else ' Moving ' if self.move else ' Copying ', self.source)
        )
        self.source_row.x = 2    # copy_progress.nml:69
        self.source_row.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # copy_progress.nml:70

        self.dest_row.y = 2    # copy_progress.nml:76
        self.dest_row.text = _bind(    # copy_progress.nml:80
            lambda _o: '' if self.measuring else self.fit(' into ' if self.packing else ' to ', self.dest)
        )
        self.dest_row.tooltip = _bind(    # copy_progress.nml:81
            lambda _o: self.whole(' into ' if self.packing else ' to ', self.dest)
        )
        self.dest_row.x = 2    # copy_progress.nml:78
        self.dest_row.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # copy_progress.nml:79

        self.file_bar.y = 4    # copy_progress.nml:86
        self.file_bar.value = _bind(lambda _o: self.file_done)    # copy_progress.nml:90
        self.file_bar.total = _bind(lambda _o: self.file_bytes)    # copy_progress.nml:91
        self.file_bar.x = 4    # copy_progress.nml:88
        self.file_bar.width = _bind(lambda _o: max(0, _o.parent.width - 8))    # copy_progress.nml:89

        self.file_count.y = 5    # copy_progress.nml:95
        self.file_count.align = 'center'    # copy_progress.nml:99
        self.file_count.text = _bind(    # copy_progress.nml:100
            lambda _o: '' if self.measuring else self.count(self.file_done, self.file_bar.percent)
        )
        self.file_count.x = 2    # copy_progress.nml:97
        self.file_count.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # copy_progress.nml:98

        self.total_bar.y = 6    # copy_progress.nml:104
        self.total_bar.value = _bind(lambda _o: self.done)    # copy_progress.nml:108
        self.total_bar.total = _bind(lambda _o: self.total)    # copy_progress.nml:109
        self.total_bar.x = 4    # copy_progress.nml:106
        self.total_bar.width = _bind(lambda _o: max(0, _o.parent.width - 8))    # copy_progress.nml:107

        self.total_count.y = 7    # copy_progress.nml:113
        self.total_count.align = 'center'    # copy_progress.nml:117
        self.total_count.text = _bind(    # copy_progress.nml:118
            lambda _o: '' if self.measuring else self.count(self.done, self.total_bar.percent)
        )
        self.total_count.x = 2    # copy_progress.nml:115
        self.total_count.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # copy_progress.nml:116

        self.pace_row.y = 8    # copy_progress.nml:122
        self.pace_row.align = 'center'    # copy_progress.nml:126
        self.pace_row.text = _bind(    # copy_progress.nml:127
            lambda _o: self.status(self.note, self.speed, self.left)
        )
        self.pace_row.x = 2    # copy_progress.nml:124
        self.pace_row.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # copy_progress.nml:125

        self.frame_total.name = 'frame-total'    # copy_progress.nml:132
        self.frame_total.width = _bind(    # copy_progress.nml:133
            lambda _o: min(display_width(_o.text), max(0, _o.parent.width - 4))
        )
        self.frame_total.text = _bind(    # copy_progress.nml:137
            lambda _o: '' if self.measuring else self.total_text(self.total)
        )
        self.frame_total.x = _bind(    # copy_progress.nml:135
            lambda _o: max(0, (_o.parent.width - _o.width) // 2)
        )
        self.frame_total.y = _bind(    # copy_progress.nml:136
            lambda _o: max(0, _o.parent.height - _o.height)
        )

        self._navml_built(__class__)
