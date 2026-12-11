"""``[plugin_api]`` in ``navigator.ini``: how the API client sends, and what it keeps."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar, cast

from navigator.settings import SETTINGS, Section, Setting

from navigator_plugin_api.send import Options


class ApiData(Section):
    """The API client's settings.  Not DN's: a departure, asked for."""

    name = "plugin_api"
    title = "API client"

    #: The switches its Settings page shows as one cluster of boxes.
    OPTIONS: ClassVar[tuple[str, ...]] = ("follow_redirects", "verify_tls", "enter_opens")

    timeout: int = Setting(30, doc="Seconds a request waits for its answer")
    follow_redirects: bool = Setting(True, doc="A request follows the redirects it is answered with")
    verify_tls: bool = Setting(True, doc="An https request checks the server's certificate")
    max_body: int = Setting(10 * 1024 * 1024, doc="The most of a response's body that is read, in bytes")
    history_limit: int = Setting(500, doc="How many sent requests History keeps")
    enter_opens: bool = Setting(True, doc="Enter on a .bru file opens it in the API client")


def settings() -> ApiData:
    """``SETTINGS.plugin_api``, once the plugin has registered its section."""
    return cast(ApiData, getattr(SETTINGS, ApiData.name))


def options() -> Options:
    """The sending options these settings make."""
    found = settings()
    return Options(timeout=float(found.timeout), follow_redirects=bool(found.follow_redirects),
                   verify_tls=bool(found.verify_tls), max_body=int(found.max_body))


def data_folder(name: str) -> Path:
    """*name* (``requests``, ``responses``) in the plugin's own data directory,
    ``$XDG_DATA_HOME/navigator/plugin-data/api/`` -- what ``Plugin.data_dir``
    is -- made if need be: where a request or response saved nowhere is offered
    a place, never Navigator's working directory."""
    from navigator.settings import data_dir

    folder = data_dir() / "plugin-data" / "api" / name
    folder.mkdir(parents=True, exist_ok=True)
    return folder
