"""The API client's commands."""

from __future__ import annotations

from navkit.commands import Command


class NewRequest(Command):
    """Utilities > Plugins > API client > *New request*: a request in the active panel's directory."""

    title = "New request"


class SendRequest(Command):
    """The request window's *Send* (Ctrl+Enter): the request sent, its answer shown."""

    title = "Send request"


class StopRequest(Command):
    """The request window's *Stop*: the request under way ended."""

    title = "Stop request"


class SaveRequest(Command):
    """The request window's *Save* (F2): the request written back to its ``.bru`` file."""

    title = "Save request"


class ViewResponse(Command):
    """The request window's F3: the response's body in a viewer window of its own."""

    title = "View response"


class ResponseTree(Command):
    """The request window's Shift+F3: a JSON response's body as F3's data tree."""

    title = "Response as tree"


class SaveResponse(Command):
    """The request window's Shift+F2: the response's body written to a file."""

    title = "Save response"


__all__ = ["NewRequest", "ResponseTree", "SaveRequest", "SaveResponse", "SendRequest", "StopRequest",
           "ViewResponse"]
