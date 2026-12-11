"""The API client's commands."""

from __future__ import annotations

from dataclasses import dataclass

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




class ImportCurl(Command):
    """Utilities > Plugins > API client > *Import cURL*: a ``curl`` command pasted, opened as a request."""

    title = "Import cURL"


class EditEnvironments(Command):
    """Utilities > Plugins > API client > *Environments*: the collection's environments and their variables."""

    title = "Environments"


class ShowHistory(Command):
    """Utilities > Plugins > API client > *History*: what was sent, newest first."""

    title = "API history"


class CopyRequestCurl(Command):
    """The request window's *Copy as cURL*: the request, variables filled in, as a ``curl`` command."""

    title = "Copy as cURL"


@dataclass(frozen=True, slots=True)
class OpenBru(Command):
    """A panel's right-click *Open in API client* on a ``.bru`` file."""

    path: str = ""


@dataclass(frozen=True, slots=True)
class CopyBruCurl(Command):
    """A panel's right-click *Copy as cURL* on a ``.bru`` file: the request as written."""

    path: str = ""


class OpenHistoryEntry(Command):
    """History's Enter: the request as it was sent, in a request window of its own, unsaved."""

    title = "Open request"


class ViewHistoryResponse(Command):
    """History's F3: the answer it got, in a viewer window."""

    title = "View response"


class DeleteHistoryEntry(Command):
    """History's Del: the entry under the cursor deleted."""

    title = "Delete entry"


class ClearHistory(Command):
    """History's *Clear*: every entry deleted."""

    title = "Clear history"


class ImportPostman(Command):
    """Utilities > Plugins > API client > *Import Postman*: a Postman collection made a Bruno collection."""

    title = "Import Postman collection"


class ImportOpenApi(Command):
    """Utilities > Plugins > API client > *Import OpenAPI*: an OpenAPI 3 document made a collection."""

    title = "Import OpenAPI"


__all__ = ["ImportOpenApi", "ImportPostman", "ClearHistory", "DeleteHistoryEntry", "OpenHistoryEntry", "ViewHistoryResponse",
           "CopyBruCurl", "CopyRequestCurl", "EditEnvironments", "ImportCurl", "NewRequest", "OpenBru", "ResponseTree",
           "SaveRequest", "SaveResponse", "SendRequest", "ShowHistory", "StopRequest", "ViewResponse"]
