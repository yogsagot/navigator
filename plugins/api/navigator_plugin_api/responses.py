"""A response as the API client shows it: its size in words, a name telling the viewer what it is."""

from __future__ import annotations

from navigator_plugin_api import send


def human(size: int) -> str:
    """*size* bytes as ``512 B``, ``4.2 KB``, ``1.3 MB``."""
    value = float(size)
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return f"{int(value)} {unit}" if unit == "B" else f"{value:.1f} {unit}"
        value /= 1024
    return f"{size} B"


def response_name(response: send.Response) -> str:
    """A name for the response's body that tells the viewer what it is."""
    kind = response.content_type
    for part, extension in (("json", "json"), ("html", "html"), ("xml", "xml"), ("markdown", "md"),
                            ("yaml", "yaml"), ("csv", "csv"), ("javascript", "js"), ("css", "css")):
        if part in kind:
            return f"response.{extension}"
    return "response.txt"


__all__ = ["human", "response_name"]
