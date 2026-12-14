"""The option strip's picture: the page's own rules for its colours, which the library's sheet has none of."""

from typing import Any

RULES = """
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
"""


async def stage(app: Any, window: Any) -> Any:
    """Load the page's rules over the scheme, and open the window as an application would, active."""
    from navigator.lib.appearance.scheme import DEFAULT_THEME, load_scheme

    app.stylesheet = load_scheme(DEFAULT_THEME, ("option-strip.nss", RULES))
    desktop = window.parent
    desktop.remove(window)
    desktop.open(window)
    return window
