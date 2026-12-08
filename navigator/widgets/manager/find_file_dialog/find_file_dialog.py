"""What OK means in *Find File*: a :class:`~navigator.lib.file_ops.filefind.FindRequest`
-- or, in *Replace in Files* (*replacing*), a
:class:`~navigator.lib.file_ops.filereplace.ReplaceRequest`.

The dialog opens as it was last left: DN's ``FindRec``, written back on OK
only and first ``*.*`` (here ``*``, which needs no dot) with no text.  DN's
configuration kept only its options and scope (``DNUTIL.PAS``), never the
mask or text; here all of it lasts the session.
"""

from __future__ import annotations

from typing import Any

from navkit.events import Event
from navkit.i18n import tr
from navml.widgets.dialog.dialog import Dialog

from navigator.lib.file_ops import filefind
#: The last answers: the mask and text, the five boxes as bits, the scope,
#: and *Advanced search*'s lines and kinds, as typed.
_session: dict[str, Any] = {
    "mask": filefind.filetypes.ALL_FILES,
    "text": "",
    "options": 4,  # *Recursive search*
    "scope": filefind.SCOPES.index("directory"),
    "advanced": {"after": "", "before": "", "greater": "", "less": "", "kinds": 0},
}

#: Replace in files' own, so that what it was last left at is not Find's.
_replace_session: dict[str, Any] = {key: (dict(value) if isinstance(value, dict) else value)
                                    for key, value in _session.items()} | {"replacement": ""}


class FindFileDialog(Dialog):
    """DN's ``dlgFileFind``: what to look for, how, and where."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        session = self.session
        self.mask.value = session["mask"]
        self.text.value = session["text"]
        if self.replacing:
            self.replacement.value = session["replacement"]
        self.options.value = session["options"]
        self.scope.value = session["scope"]
        self.limits = dict(session["advanced"])

    @property
    def session(self) -> dict[str, Any]:
        """Where this dialog's answers are kept: Find's, or Replace in files'."""
        return _replace_session if self.replacing else _session

    def _remember(self) -> str:
        """Keep the answers as they are now for the next opening: DN's
        ``FindRec`` and ``AdvanceSearchData``.  Answers the mask -- DN's
        ``DelSpaces``, an empty one made ``x_x``."""
        session = self.session
        mask = self.mask.value.replace(" ", "") or filefind.filetypes.ALL_FILES
        session["mask"], session["text"] = mask, self.text.value
        if self.replacing:
            session["replacement"] = self.replacement.value
        session["options"] = self.options.value
        session["scope"] = self.scope.value
        session["advanced"] = dict(self.limits)
        return mask

    def accept(self) -> Any:
        mask = self._remember()
        options = self.options.value
        kinds = frozenset(
            name for index, name in enumerate(filefind.KINDS) if self.limits["kinds"] & (1 << index)
        )
        request = filefind.FindRequest(
            mask=mask,
            text=self.text.value,
            advanced=bool(options & 1),
            case=bool(options & 2),
            recursive=bool(options & 4),
            words=bool(options & 8),
            scope=filefind.SCOPES[self.scope.value],
            limits=filefind.Advanced(
                after=filefind.parse_time(self.limits["after"]),
                before=filefind.parse_time(self.limits["before"]),
                greater=filefind.parse_size(self.limits["greater"]),
                less=filefind.parse_size(self.limits["less"]),
                kinds=kinds,
            ),
            regex=bool(options & 16),
        )
        if not self.replacing:
            return request
        from navigator.lib.file_ops.filereplace import ReplaceRequest

        return ReplaceRequest(request, self.replacement.value)

    def close_refusal(self) -> str | None:
        """Why OK cannot close the dialog: no text to replace, a pattern or
        a replacement that does not compile -- or None.

        Not ``refusal``: that is navkit's ``Widget.refusal(command)``, which
        ``enables()`` asks for every command a key here runs."""
        from navigator.lib.file_ops import filereplace

        if self.replacing and not self.text.value:
            return tr("Type the text to replace")
        request = filefind.FindRequest(text=self.text.value, case=bool(self.options.value & 2),
                                       words=bool(self.options.value & 8), regex=bool(self.options.value & 16))
        return filereplace.check(filereplace.ReplaceRequest(request, self.replacement.value if self.replacing else ""))

    async def on_pick_click(self, event: Event) -> bool:
        """OK: say why when :meth:`close_refusal` gives a reason; else remember the lines and close the box
        with :meth:`accept`'s answer."""
        reason = self.close_refusal()
        if reason is not None:
            self.spawn(self.refuse(reason))
            return True
        self.record_history()
        self.close(self.accept())
        return True

    async def refuse(self, reason: str) -> None:
        """Say *reason* in an *Error* box over the dialog."""
        from navml.widgets.dialog.control import escape_caption

        await Dialog(title=tr("Error"), prompt=escape_caption(reason), buttons="ok").execute(self.application)

    async def ask_advanced(self) -> None:
        """*Advanced...*: the limits, and *Advanced search* ticked once they are set.

        OK here is kept even if *Find File* is cancelled after, as DN's
        ``RSearchAdvance`` wrote ``AdvanceSearchData`` and the dialog's
        ``FindRec`` at once."""
        from navigator.widgets.manager.advanced_search_dialog import AdvancedSearchDialog

        answer = await AdvancedSearchDialog(self.limits).execute(self.application)
        if answer is not None:
            self.limits = answer
            self.options.value |= 1
            self._remember()
