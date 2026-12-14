"""The cluster page's picture: the page's own rules for the ``Picks`` it defines."""

from typing import Any

RULES = """
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
"""


async def stage(app: Any, dialog: Any) -> None:
    """Load the page's rules over the scheme."""
    from navigator.lib.appearance.scheme import DEFAULT_THEME, load_scheme

    app.stylesheet = load_scheme(DEFAULT_THEME, ("cluster.nss", RULES))
