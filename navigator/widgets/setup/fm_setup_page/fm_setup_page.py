"""What OK means in *File Manager Setup*: the ``[file_manager]`` section's new
values.  Its check boxes and radio buttons say what they edit (``key:``);
the tag character and the Miller column width are read here."""

from __future__ import annotations

import sys
from typing import Any

from navigator.widgets.setup.settings_page import SettingsPage

#: The narrowest *Miller column width* takes: ``miller_view.MIN_WIDTH``.
MIN_WIDTH = 12

#: The *Behavior* items only Linux's desktop plumbing does: the freedesktop
#: Trash (macOS's Finder keeps another), udisks' loop devices and GIO/KIO's
#: applications.  Greyed elsewhere, by their English captions.
LINUX_ONLY = ("F8 moves to Trash", "ENTER mounts disc images", "Pass other files to desktop")

#: Whether :data:`LINUX_ONLY` is greyed: off Linux.  ``tools/screenshot.py``
#: clears it, so Help's pictures show the page as Linux does wherever painted.
GREYS_LINUX_ONLY = not sys.platform.startswith("linux")


class FMSetupPage(SettingsPage):
    """DN's ``TFMSetup``: Options, Show and TagChar, and the right button."""

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.tag_sign.value = self.section.tag_sign
        self.tag_sign.tooltip = self.section.tooltip("tag_sign")
        self.miller_width.value = str(self.section.miller_width)
        self.miller_width.tooltip = self.section.tooltip("miller_width")
        if GREYS_LINUX_ONLY:
            self.behavior.enable_mask = linux_only_mask(self.behavior.items, english=BEHAVIOR_ITEMS)

    def accept(self) -> dict[str, Any]:
        return {
            **super().accept(),
            # One character, or the one it had.
            "tag_sign": self.tag_sign.value.strip()[:1] or self.section.tag_sign,
            "miller_width": self._miller_width(),
        }

    def _miller_width(self) -> int:
        try:
            return max(MIN_WIDTH, int(self.miller_width.value.strip()))
        except ValueError:
            return self.section.miller_width


#: *Behavior*'s items in English, in their order (the markup's).
BEHAVIOR_ITEMS = ("Auto change directory", "Drag-and-drop from columns", "Beep after copy", "ENTER opens archive",
                  "ENTER mounts disc images", "SPACE toggles selection", "DEL erases file(s)", "Use ←/→ keys",
                  "BS - go to upper directory", "Auto refresh panels", "F8 moves to Trash",
                  "Pass other files to desktop", "Return to last cursor position")


def linux_only_mask(items: list[str], english: tuple[str, ...] = BEHAVIOR_ITEMS) -> int:
    """An ``enable_mask`` over *items* with :data:`LINUX_ONLY`'s cleared, found by
    their place in *english* (the captions may be translated)."""
    mask = (1 << len(items)) - 1
    for caption in LINUX_ONLY:
        if caption in english:
            mask &= ~(1 << english.index(caption))
    return mask
