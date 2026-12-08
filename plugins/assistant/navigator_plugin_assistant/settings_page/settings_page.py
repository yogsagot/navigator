"""Options > Settings > Assistant: the keyed controls, and *API key...*."""

from __future__ import annotations

import asyncio

from navkit.i18n import tr
from navml.widgets.dialog.dialog import Dialog

from navigator.widgets.setup.settings_page import SettingsPage

from navigator_plugin_assistant import keys


class AssistantSettingsPage(SettingsPage):
    """``[plugin_assistant]``'s settings, and where the key is kept."""

    def mounted(self) -> None:
        super().mounted()
        self.spawn(self._say_where())

    async def _say_where(self) -> None:
        where = await asyncio.to_thread(keys.where_kept)
        self.key_place.text = {
            "keyring": tr("The key is in the keyring"),
            "environment": tr("The key is ANTHROPIC_API_KEY's"),
            "settings": tr("The key is in navigator.ini, as plain text"),
        }.get(where, tr("No key: the SDK's own login is used, if there is one"))

    async def set_key(self) -> None:
        """The key asked for, never shown; kept in the keyring when ticked, else in ``navigator.ini``."""
        from navigator.lib.drives import credentials
        from navigator.settings import save_or_say
        from navigator.widgets.drives.password_dialog import PasswordDialog

        from navigator_plugin_assistant.settings import settings

        app = self.application
        can_keep = await asyncio.to_thread(credentials.keyring_available)
        answer = await PasswordDialog(tr("Anthropic API key (empty: none)"), can_keep=can_keep,
                                      title=tr("API key")).execute(app)
        if answer is None:
            return
        key, keep = answer
        key = key.strip()
        if keep:
            refused = await asyncio.to_thread(keys.keep_in_keyring, key)
            if refused:
                await Dialog(title=tr("API key"), prompt=tr("The keyring would not keep it: {reason}").format(
                    reason=refused), buttons="ok").execute(app)
                return
            settings().api_key = ""
        else:
            await asyncio.to_thread(keys.keep_in_keyring, "")
            settings().api_key = key
        save_or_say("plugin_assistant", app)
        await self._say_where()
