"""The mail plugin's tests: run from Navigator's repository root (``pytest plugins/mail/tests``)
or from ``plugins/mail``.  Messages are made with the standard library's ``email``."""

from __future__ import annotations

import sys
from email.message import EmailMessage
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
PACKAGE = PROJECT / "navigator_plugin_mail"
sys.path.insert(0, str(PROJECT))
sys.path.insert(0, str(PROJECT.parent.parent))  # Navigator itself, from a checkout


def message(subject: str = "Hello", *, body: str = "Plain body.\n", html: str = "", attachments=(),
            date: str = "Tue, 01 Dec 2026 10:00:00 +0000", forwarded: EmailMessage | None = None) -> EmailMessage:
    """A message with a text body, maybe an HTML one, *attachments* as ``(name, bytes, type)``, maybe a forwarded one."""
    made = EmailMessage()
    made["From"] = "Ann <ann@example.org>"
    made["To"] = "Bob <bob@example.org>"
    made["Subject"] = subject
    made["Date"] = date
    made["Message-ID"] = f"<{abs(hash(subject))}@example.org>"
    made.set_content(body)
    if html:
        made.add_alternative(html, subtype="html")
    for name, data, kind in attachments:
        main, sub = kind.split("/")
        made.add_attachment(data, maintype=main, subtype=sub, filename=name)
    if forwarded is not None:
        made.add_attachment(forwarded)
    return made


def mbox(path: Path, messages) -> Path:
    """An mbox file of *messages*, each after its ``From `` line."""
    with open(path, "wb") as stream:
        for each in messages:
            stream.write(b"From ann@example.org Tue Dec  1 10:00:00 2026\n")
            stream.write(each.as_bytes())
            stream.write(b"\n\n")
    return path
