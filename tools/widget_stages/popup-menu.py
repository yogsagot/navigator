"""The popup's picture: run as an application runs it, so its boxes open."""

import asyncio
from typing import Any


async def stage(app: Any, popup: Any) -> None:
    """Take the popup off the screen the tool put it on and execute it, as a dialog is."""
    popup.parent.remove(popup)
    asyncio.get_running_loop().create_task(popup.execute(app))
