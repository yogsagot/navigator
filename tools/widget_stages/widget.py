"""The widget page's picture: the page's own rules for the ``Level`` it defines."""

from typing import Any

RULES = """
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
"""


async def stage(app: Any, board: Any) -> None:
    """Load the page's rules over the scheme."""
    from navigator.lib.appearance.scheme import DEFAULT_THEME, load_scheme

    app.stylesheet = load_scheme(DEFAULT_THEME, ("widget.nss", RULES))
