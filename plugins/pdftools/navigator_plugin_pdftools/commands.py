"""The PDF tools' commands, run from outside any widget (``host.register_command``)."""

from __future__ import annotations

from navkit.commands import Command


class MergePdfs(Command):
    """*Merge...*: the selected PDFs into one."""

    title = "Merge PDF files"


class SplitPdf(Command):
    """*Split into pages*: every page of the PDF a file of its own."""

    title = "Split PDF into pages"


class ExtractPages(Command):
    """*Extract pages...*: some pages of the PDF into a new one."""

    title = "Extract PDF pages"


class RotatePages(Command):
    """*Rotate pages...*: pages of the PDF turned."""

    title = "Rotate PDF pages"


class EncryptPdf(Command):
    """*Encrypt...*: the PDF locked with a password."""

    title = "Encrypt PDF"


class DecryptPdf(Command):
    """*Decrypt...*: a password-locked PDF written without its password."""

    title = "Decrypt PDF"
