"""The preview plugin's command."""

from __future__ import annotations

from navkit.commands import Command


class SwitchPreview(Command):
    """Editor > Options > *Split preview* (not DN's): a Markdown or HTML text
    rendered beside itself, as F3's *Markup view* shows it.  Navigator's own
    command until 2026-12-11, its name kept."""

    title = "Split preview"
