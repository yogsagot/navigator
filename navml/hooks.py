"""The hooks navml's widgets fire (``navkit.hooks``): declared here, so that
the name exists whenever the widget does and a plugin can subscribe to it
before the first window opens.  ``navigator.lib.plugins.hooks`` lists these
with Navigator's own."""

from __future__ import annotations

from navkit.hooks import declare

declare(
    "window.opened",
    "A window was put on a desktop (``Desktop.open``), after it is active.",
    window="the Window",
    desktop="the Desktop",
)
declare(
    "window.closed",
    "A window was taken off a desktop (``Desktop.close_window``), after the one under it is active.",
    window="the Window, no longer on the desktop",
    desktop="the Desktop",
)
declare(
    "dialog.opened",
    "A dialog is about to be shown (``Dialog.execute``), built but not yet on the screen: a handler may change "
    "its controls' values or add to it.  Every modal dialog, Navigator's boxes and questions among them.",
    dialog="the Dialog",
    app="the Application it is shown in",
)
declare(
    "dialog.closed",
    "A dialog came down (``Dialog.execute`` returned or was cancelled).",
    dialog="the Dialog",
    answer="what it answered: its ``accept()``'s value, or None for Cancel",
)
