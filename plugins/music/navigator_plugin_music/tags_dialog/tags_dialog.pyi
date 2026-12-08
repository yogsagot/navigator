# navml: generated
"""The merged surface of ``navigator_plugin_music.tags_dialog.tags_dialog``."""

from typing import Any as _Any

from navml.component import Component as _Component
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.static_text import StaticText

from typing import Any
from navkit.i18n import tr_n


class TagsDialog(Dialog, _Component):
    subject: StaticText
    title_field: Field
    artist: Field
    album: Field
    albumartist: Field
    date: Field
    tracknumber: Field
    discnumber: Field
    genre: Field
    def __init__(self, shared: dict[str, str] | None = ..., count: int = ..., subject: str = ..., **kwargs: Any) -> None: ...
    def accept(self) -> dict[str, str]: ...
    shared: _Any
