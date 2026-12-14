"""The menu box's picture: its entries enabled, as in an application that runs their commands."""

from typing import Any


async def stage(app: Any, box: Any) -> None:
    """Let every command run, so only the entry marked ``disabled`` shows greyed."""
    app.command_enabled = lambda command, *where: True
