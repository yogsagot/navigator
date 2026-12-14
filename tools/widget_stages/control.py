"""The control page's picture: the page's own rules for the ``Stepper`` it defines."""

from typing import Any

RULES = """
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
"""


async def stage(app: Any, dialog: Any) -> None:
    """Load the page's rules over the scheme."""
    from navigator.lib.appearance.scheme import DEFAULT_THEME, load_scheme

    app.stylesheet = load_scheme(DEFAULT_THEME, ("control.nss", RULES))
