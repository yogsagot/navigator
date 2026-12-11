"""Split preview for Navigator's editor: a Markdown or HTML text rendered beside itself.

A plugin (``plugin.toml``'s entry is :class:`PreviewPlugin`): *Editor > Options >
Split preview* (Ctrl+Shift+P, or ``Split`` on the bottom frame) shows the text
rendered as F3 renders it, in a pane right of the text (:mod:`.preview_view`),
kept up with what is typed.  Navigator's own until 2026-12-11, built on the
editor's extension API (``Host.register_editor_pane``, ``register_widget_command``,
``add_editor_option``): its menu item keeps its place, its command its name, and
a split saved before it became a plugin comes back as this pane (``replaces``).
"""

from __future__ import annotations

from typing import Any

from navkit.i18n import tr

from navigator.plugin import Plugin

from navigator_plugin_preview import preview_view
from navigator_plugin_preview.commands import SwitchPreview

#: The option strip's spelling at the Unicode and the Nerd tier: two columns
#: side by side (nf-fa-columns).
SPELLINGS = ("‖", "")


async def switch_preview(window: Any, command: SwitchPreview) -> None:
    """*Split preview*: the rendered text beside the text, or not."""
    window.toggle_pane(preview_view.PANE)


def refusal(window: Any, command: SwitchPreview) -> str:
    """Why *Split preview* is greyed: the text is not one it renders (while it is not on)."""
    return "" if window.pane == preview_view.PANE else window.pane_refusal(preview_view.PANE)


def checks(window: Any, command: SwitchPreview) -> bool:
    """Ticked on the menu, and lit on the strip, while the preview is shown."""
    return window.pane == preview_view.PANE


def option(editor: Any) -> Any:
    """The option strip's *Split*: shown only for a text it renders, lit while the preview is on."""
    from navml.widgets.option_strip import OptionItem, option_label

    def label() -> str:
        if preview_view.refusal(editor):
            return ""
        return option_label(tr("Split"), SPELLINGS, editor.glyphs)

    return OptionItem(SwitchPreview, label, tooltip=lambda: tr("Show a Markdown or HTML text rendered beside itself"))


class PreviewPlugin(Plugin):
    """What ``plugin.toml``'s entry names: the pane, its command and key, the menu item and the strip's item."""

    def register(self) -> None:
        from navigator.widgets.editor.edit_window import EditWindow

        # "preview": what a record or a desktop saved before the plugin calls it.
        preview_view.PANE = self.host.register_editor_pane("", preview_view.make, refusal=preview_view.refusal,
                                                           replaces="preview")
        self.host.register_widget_command(EditWindow, SwitchPreview, switch_preview, refusal=refusal, checks=checks)
        # Needs the kitty keyboard protocol; the menu reaches it anywhere.
        self.host.register_keys(EditWindow, {"ctrl+shift+p": SwitchPreview})
        self.host.add_editor_option(option)

    async def start(self, app: Any) -> None:
        from navigator.widgets.editor.commands import SwitchSoftWrap
        from navigator.widgets.editor.edit_window import EditWindow

        def add_item(window: Any) -> None:
            # Where it was when it was Navigator's: after Soft wrap.
            item = self.host.add_menu_item(window.edit_menu_options, tr("Split ~p~review"), SwitchPreview,
                                           after=SwitchSoftWrap, in_place=True)
            item.tooltip = tr("Show a Markdown or HTML text rendered beside itself")
            item.help_topic = f"{self.host.help_prefix}/README.md"

        self.host.each_window(EditWindow, add_item)


__all__ = ["PreviewPlugin", "SwitchPreview"]
