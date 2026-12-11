"""The language server's extension of a text: opening it on its server, following its edits, its problems.

One :class:`LspExtension` follows each text the *Language server* switch is on
for (:func:`switched`), made and dropped by the editor
(:mod:`navigator.lib.editor.extensions`).  It finds the server ``lsp.ini``
names for the file and the project's root on a thread, opens the text there
(:class:`~navigator_plugin_lsp.sync.TextSync`), hands it every edit, tells
it of saves, closes it when the last view leaves -- and gives the server's
problems as the text's marks.
"""

from __future__ import annotations

import asyncio
import weakref
from pathlib import Path
from typing import Any, Sequence

from navkit.i18n import tr

from navigator.lib.editor.extensions import EditorExtension, TextChange
from navigator_plugin_lsp import config, servers
from navigator_plugin_lsp.client import LanguageClient
from navigator_plugin_lsp.sync import TextSync

#: The name the extension is registered under: the plugin's own
#: (``Host.own("")``), set again from what the host answers when it registers.
NAME = "plugin_lsp"

#: The *Language server* switch of each text that has been asked it: one for
#: the text, its views sharing it, seeded from ``[plugin_lsp] enabled``.
SWITCHED: weakref.WeakKeyDictionary[Any, bool] = weakref.WeakKeyDictionary()


def switched(editor: Any) -> bool:
    """Whether *editor*'s text is to be open on a language server."""
    from navigator.settings import SETTINGS

    buffer = editor.buffer
    if buffer not in SWITCHED:
        SWITCHED[buffer] = bool(SETTINGS.plugin_lsp.enabled)
    return SWITCHED[buffer]


def switch(editor: Any, on: bool) -> None:
    """*Language server* switched for *editor*'s text, in every view of it."""
    SWITCHED[editor.buffer] = on
    editor.follow_extensions()


def of(editor: Any) -> LspExtension | None:
    """*editor*'s text's extension, while it has one."""
    found = editor.extension(NAME)
    return found if isinstance(found, LspExtension) else None


def sync_of(editor: Any) -> TextSync | None:
    """The text open on its server, opened or being started, or None."""
    extension = of(editor)
    return extension.sync if extension is not None else None


def ready(editor: Any) -> TextSync | None:
    """The text open on a server that has started, or None."""
    sync = sync_of(editor)
    return sync if sync is not None and sync.client.state == "ready" else None


class LspExtension(EditorExtension):
    """A text on its language server."""

    @classmethod
    def wants(cls, editor: Any) -> bool:
        if getattr(editor.parent, "use_set", None) is not None:
            # A temporary copy of a file on another drive: a server would
            # take its name, and its folder for the project.  Not yet.
            return False
        return editor.path is not None and switched(editor)

    def __init__(self, buffer: Any, path: Path | None) -> None:
        super().__init__(buffer, path)
        #: The text open on the server, once its server is known; else None.
        self.sync: TextSync | None = None
        self._closed = False

    def opened(self, editor: Any) -> None:
        editor.spawn(self._open(editor))

    async def _open(self, editor: Any) -> None:
        path = self.path
        assert path is not None
        spec = await asyncio.to_thread(config.spec_for, path)
        if spec is None:
            return
        root = await asyncio.to_thread(config.root_for, path, spec)
        if self._closed:
            return
        client = servers.client_for(spec, root)
        sync = TextSync(client, self.buffer, path, spec.language, notify=self.refresh)
        self.sync = sync
        offer_edits(editor, client)
        sync.open()
        if await client.wait_started():
            return
        if self.sync is sync:
            sync.close()
            self.sync = None
        if servers.first_failure(client):
            editor.say(tr("The language server {name} could not be started: {why}").format(
                name=spec.name, why=client.failure), tr("Language server"))

    def closed(self) -> None:
        self._closed = True
        sync, self.sync = self.sync, None
        if sync is not None:
            client = sync.client
            sync.close()
            servers.released(client)

    def changed(self, change: TextChange) -> None:
        if self.sync is not None:
            self.sync.changed(change)

    def saved(self, editor: Any) -> None:
        if self.sync is not None:
            self.sync.saved()

    def typed(self, editor: Any, char: str) -> None:
        from navigator_plugin_lsp import completing

        completing.typed(editor, char)

    def marks(self) -> Sequence[Any]:
        return self.sync.problems if self.sync is not None else ()


def offer_edits(editor: Any, client: LanguageClient) -> None:
    """Let *client*'s ``workspace/applyEdit`` requests be made by an editor:
    the one with the keyboard, else *editor*."""
    if client.apply_edit is not None:
        return
    app = editor.application

    async def apply(edit: Any) -> bool:
        from navigator.widgets.editor.file_editor.file_editor import FileEditor
        from navigator_plugin_lsp.refactoring import apply_workspace_edit

        focused = getattr(app, "focused", None)
        target = focused if isinstance(focused, FileEditor) else editor
        if target.application is None:
            return False
        return await apply_workspace_edit(target, edit, client.encoding)

    client.apply_edit = apply
