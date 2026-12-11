"""What the environments box does: environments added, renamed, removed, their variables edited.

The box works on copies (:class:`~navigator_plugin_api.environments.Draft`) and
changes nothing until OK; then :func:`navigator_plugin_api.environments.apply`
writes them.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from navkit.i18n import tr
from navkit.reactive import effect

from navml.widgets.dialog.dialog import Dialog

from navigator_plugin_api import collection, secrets
from navigator_plugin_api.bru import Entry
from navigator_plugin_api.environments import Changes, Draft


class EnvironmentsDialog(Dialog):
    """A collection's environments, read beforehand and written on OK (:mod:`navigator_plugin_api.environments`)."""

    def __init__(self, root: Path, drafts: list[Draft], **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.root = root
        self.drafts = drafts
        self.removed: list[Draft] = []
        self._shown: Draft | None = None
        self.title = tr("Environments -- {name}").format(name=collection.name_of(root))
        self.note.text = (tr("A secret's value is kept in the keyring, never in the collection's files")
                          if secrets.available() else
                          tr("No keyring: a secret's value is not kept -- put it in the collection's .env"))
        self._list()

    def mounted(self) -> None:
        super().mounted()
        effect(self, EnvironmentsDialog._follow_cursor)

    def _list(self, cursor: int | None = None) -> None:
        self.names.items = [draft.name for draft in self.drafts]
        if cursor is not None:
            self.names.cursor = cursor
        self._show(self.current())

    def current(self) -> Draft | None:
        """The environment under the cursor."""
        index = self.names.cursor
        return self.drafts[index] if 0 <= index < len(self.drafts) else None

    def _keep(self) -> None:
        if self._shown is not None:
            self._shown.vars = self.variables.entries
            self._shown.secret = set(self.variables.secrets or set())

    def _show(self, draft: Draft | None) -> None:
        self._keep()
        self._shown = draft
        self.variables.secrets = set(draft.secret) if draft is not None else set()
        self.variables.entries = draft.vars if draft is not None else []
        self.variables.disabled = draft is None

    def _follow_cursor(self) -> None:
        _ = self.names.cursor
        draft = self.current()
        if draft is not self._shown:
            self._show(draft)

    async def _ask_name(self, title: str, seed: str) -> str | None:
        from navigator.widgets.shell.edit_line_dialog import EditLineDialog

        app = self.application
        if app is None:
            return None
        box = EditLineDialog(seed, history="plugin_api_environment")
        box.title = title
        name = await box.execute(app)
        name = (name or "").strip()
        if not name:
            return None
        if any(ch in name for ch in "/\\") or name.startswith("."):
            await Dialog(title=tr("Error"), prompt=tr("An environment's name cannot hold / or start with a dot"),
                         buttons="ok").execute(app)
            return None
        if any(draft.name == name for draft in self.drafts):
            await Dialog(title=tr("Error"), prompt=tr("There is an environment by that name already"),
                         buttons="ok").execute(app)
            return None
        return name

    async def new_environment(self) -> None:
        """*New*: an environment, named in a box, with the variables of the one under the cursor -- values empty."""
        name = await self._ask_name(tr("New environment"), "")
        if name is None:
            return
        self._keep()
        model = self.current()
        made = Draft(name, [Entry(entry.key, "", entry.enabled) for entry in (model.vars if model else [])],
                     set(model.secret) if model else set())
        self.drafts.append(made)
        self._list(len(self.drafts) - 1)

    async def rename_environment(self) -> None:
        """*Rename*: the environment under the cursor, named again (its secrets move with it on OK)."""
        draft = self.current()
        if draft is None:
            return
        name = await self._ask_name(tr("Rename environment"), draft.name)
        if name is None:
            return
        draft.name = name
        self._list(self.names.cursor)

    def remove_environment(self) -> None:
        """*Remove*: the environment under the cursor, its file deleted on OK."""
        draft = self.current()
        if draft is None:
            return
        self._shown = None
        self.drafts.remove(draft)
        if draft.was:
            self.removed.append(draft)
        self._list(max(0, self.names.cursor - 1))

    def accept(self) -> Changes:
        self._keep()
        return Changes(list(self.drafts), list(self.removed))
