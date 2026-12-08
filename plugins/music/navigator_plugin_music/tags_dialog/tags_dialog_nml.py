# navml: generated
"""Generated from ``tags_dialog.nml``.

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
from navml.widgets.dialog.dialog import Dialog    # tags_dialog.nml:1
from navml.widgets.dialog.field import Field    # tags_dialog.nml:2
from navml.widgets.dialog.static_text import StaticText    # tags_dialog.nml:3

__navml_component__ = "TagsDialog"

__all__ = ["TagsDialog"]


class TagsDialog(Dialog, _Component):
    """Music > Edit tags: a song's tags -- or what the selected songs share, a

    field left empty where they differ -- and only the fields changed are
    written.
    """

    #: The document this class was generated from.
    __navml_source__ = "tags_dialog.nml"

    #: Ids, annotated so the hand-written half completes them.
    subject: StaticText    # tags_dialog.nml:16
    title_field: Field    # tags_dialog.nml:24
    artist: Field    # tags_dialog.nml:33
    album: Field    # tags_dialog.nml:42
    albumartist: Field    # tags_dialog.nml:51
    date: Field    # tags_dialog.nml:60
    tracknumber: Field    # tags_dialog.nml:69
    discnumber: Field    # tags_dialog.nml:78
    genre: Field    # tags_dialog.nml:87

    def __init__(self, **kwargs: _Any) -> None:
        super().__init__(**kwargs)
        self.subject = StaticText(parent=self)    # tags_dialog.nml:15
        self.title_field = Field(parent=self)    # tags_dialog.nml:23
        self.artist = Field(parent=self)    # tags_dialog.nml:32
        self.album = Field(parent=self)    # tags_dialog.nml:41
        self.albumartist = Field(parent=self)    # tags_dialog.nml:50
        self.date = Field(parent=self)    # tags_dialog.nml:59
        self.tracknumber = Field(parent=self)    # tags_dialog.nml:68
        self.discnumber = Field(parent=self)    # tags_dialog.nml:77
        self.genre = Field(parent=self)    # tags_dialog.nml:86

        self.modal_width = 64    # tags_dialog.nml:9
        self.modal_height = 17    # tags_dialog.nml:10
        self.title = _bind(lambda _o: _tr('Edit Tags'), yielding=True)    # tags_dialog.nml:11
        self.help_topic = 'plugin_music/README.md#edit-tags'    # tags_dialog.nml:12
        self.buttons = 'ok-cancel'    # tags_dialog.nml:13

        self.subject.y = 1    # tags_dialog.nml:17
        self.subject.height = 1    # tags_dialog.nml:18
        self.subject.x = 2    # tags_dialog.nml:20
        self.subject.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # tags_dialog.nml:21

        self.title_field.y = 3    # tags_dialog.nml:25
        self.title_field.label_text = _bind(    # tags_dialog.nml:29
            lambda _o: _tr('~T~itle'),
            yielding=True,
        )
        self.title_field.label_width = 14    # tags_dialog.nml:30
        self.title_field.x = 2    # tags_dialog.nml:27
        self.title_field.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # tags_dialog.nml:28

        self.artist.y = 4    # tags_dialog.nml:34
        self.artist.label_text = _bind(    # tags_dialog.nml:38
            lambda _o: _tr('~A~rtist'),
            yielding=True,
        )
        self.artist.label_width = 14    # tags_dialog.nml:39
        self.artist.x = 2    # tags_dialog.nml:36
        self.artist.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # tags_dialog.nml:37

        self.album.y = 5    # tags_dialog.nml:43
        self.album.label_text = _bind(lambda _o: _tr('Al~b~um'), yielding=True)    # tags_dialog.nml:47
        self.album.label_width = 14    # tags_dialog.nml:48
        self.album.x = 2    # tags_dialog.nml:45
        self.album.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # tags_dialog.nml:46

        self.albumartist.y = 6    # tags_dialog.nml:52
        self.albumartist.label_text = _bind(    # tags_dialog.nml:56
            lambda _o: _tr('Album a~r~tist'),
            yielding=True,
        )
        self.albumartist.label_width = 14    # tags_dialog.nml:57
        self.albumartist.x = 2    # tags_dialog.nml:54
        self.albumartist.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # tags_dialog.nml:55

        self.date.y = 7    # tags_dialog.nml:61
        self.date.label_text = _bind(lambda _o: _tr('~Y~ear'), yielding=True)    # tags_dialog.nml:65
        self.date.label_width = 14    # tags_dialog.nml:66
        self.date.x = 2    # tags_dialog.nml:63
        self.date.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # tags_dialog.nml:64

        self.tracknumber.y = 8    # tags_dialog.nml:70
        self.tracknumber.label_text = _bind(    # tags_dialog.nml:74
            lambda _o: _tr('Trac~k~'),
            yielding=True,
        )
        self.tracknumber.label_width = 14    # tags_dialog.nml:75
        self.tracknumber.x = 2    # tags_dialog.nml:72
        self.tracknumber.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # tags_dialog.nml:73

        self.discnumber.y = 9    # tags_dialog.nml:79
        self.discnumber.label_text = _bind(    # tags_dialog.nml:83
            lambda _o: _tr('~D~isc'),
            yielding=True,
        )
        self.discnumber.label_width = 14    # tags_dialog.nml:84
        self.discnumber.x = 2    # tags_dialog.nml:81
        self.discnumber.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # tags_dialog.nml:82

        self.genre.y = 10    # tags_dialog.nml:88
        self.genre.label_text = _bind(lambda _o: _tr('~G~enre'), yielding=True)    # tags_dialog.nml:92
        self.genre.label_width = 14    # tags_dialog.nml:93
        self.genre.x = 2    # tags_dialog.nml:90
        self.genre.width = _bind(lambda _o: max(0, _o.parent.width - 4))    # tags_dialog.nml:91

        self._navml_built(__class__)
