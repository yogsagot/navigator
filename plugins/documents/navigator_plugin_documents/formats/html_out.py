"""A little HTML writer the converters share: text is escaped, tags are not."""

from __future__ import annotations

from html import escape


class Html:
    """HTML built up in pieces."""

    def __init__(self) -> None:
        self.parts: list[str] = []

    def text(self, text: str) -> None:
        if text:
            self.parts.append(escape(text, quote=False))

    def tag(self, raw: str) -> None:
        self.parts.append(raw)

    def element(self, name: str, text: str, **attrs: str) -> None:
        """``<name attrs>text</name>`` with *text* escaped."""
        shown = "".join(f' {key}="{escape(value)}"' for key, value in attrs.items() if value)
        self.parts.append(f"<{name}{shown}>{escape(text, quote=False)}</{name}>")

    def done(self) -> str:
        return "".join(self.parts)
