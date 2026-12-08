"""Mail for Navigator: ``.eml`` and ``.mbox`` files opened like archives.

A plugin (``plugin.toml``'s entry is :class:`MailPlugin`) adding one archive
format (``host.register_archive_reader``, :mod:`.reader`): Enter on a mail
file goes inside it -- an mbox's messages as directories, each message's
text, HTML, raw message and attachments as files -- to view with F3 and
copy out with F5.  Read-only, as a deb is.  A file with no extension (a
Thunderbird ``Inbox``, a Maildir message) opens with Ctrl+PgDn.
"""

from __future__ import annotations

from typing import cast

from navigator.plugin import Plugin
from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_mail import reader

MASKS = "*.eml;*.mbox;*.mbx"


class MailData(Section):
    """``[plugin_mail]`` in ``navigator.ini``."""

    name = "plugin_mail"
    title = "Mail"

    enter_opens_mail: bool = Setting(
        True, doc="Enter goes inside .eml and .mbox files; off, it opens them as any file (your mail program)")


def settings() -> MailData:
    return cast(MailData, getattr(SETTINGS, MailData.name))


class MailPlugin(Plugin):
    """What ``plugin.toml``'s entry names."""

    sections = (MailData,)

    def register(self) -> None:
        # The masks make Enter go inside; without them Ctrl+PgDn still does.
        masks = MASKS if settings().enter_opens_mail else ""
        self.host.register_archive_reader("mail", reader.sniff, reader.open_mail, masks=masks)
