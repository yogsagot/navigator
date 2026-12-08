"""A Jupyter notebook (``.ipynb``) as Markdown: its Markdown cells as they
are, each code cell a fenced block in the kernel's language, and what the
cell printed or returned under it -- text as text, a traceback without its
colours, a picture or other rich output as a line naming its type.
Notebook formats 4 and 3 are read."""

from __future__ import annotations

import json
import re
from typing import Any

from navigator_plugin_documents.zipread import DocumentError

_ANSI = re.compile(r"\x1b\[[0-9;]*[A-Za-z]")


def _text(value: Any) -> str:
    if isinstance(value, list):
        return "".join(str(each) for each in value)
    return str(value) if value is not None else ""


def _fence(text: str, language: str = "") -> str:
    """*text* as a fenced block, the fence longer than any run of backticks in it."""
    longest = max((len(run) for run in re.findall(r"`{3,}", text)), default=2)
    fence = "`" * (longest + 1)
    return f"{fence}{language}\n{text.rstrip(chr(10))}\n{fence}"


def _outputs(outputs: list[Any], labels: dict[str, str]) -> list[str]:
    shown = []
    for output in outputs if isinstance(outputs, list) else ():
        if not isinstance(output, dict):
            continue
        kind = output.get("output_type", "")
        if kind == "stream":
            shown.append(_fence(_ANSI.sub("", _text(output.get("text"))), "text"))
        elif kind in ("execute_result", "display_data", "pyout", "display_data"):
            data = output.get("data") if isinstance(output.get("data"), dict) else output
            if "text/markdown" in data:
                shown.append(_text(data["text/markdown"]))
            elif "text/plain" in data or "text" in data:
                shown.append(_fence(_text(data.get("text/plain", data.get("text"))), "text"))
            rich = [key for key in data if "/" in key and key not in ("text/plain", "text/markdown")]
            if rich and "text/plain" not in data and "text/markdown" not in data:
                shown.append("*" + labels["output"].format(kind=", ".join(sorted(rich))) + "*")
        elif kind in ("error", "pyerr"):
            trace = "\n".join(_ANSI.sub("", str(line)) for line in output.get("traceback") or ())
            shown.append(_fence(trace or f"{output.get('ename', '')}: {output.get('evalue', '')}", "text"))
    return shown


def to_markdown(data: bytes, *, labels: dict[str, str] | None = None) -> str:
    """The notebook *data* as Markdown.  *labels*: ``output`` (``{kind}``),
    what a picture or other rich output is shown as."""
    labels = {"output": "[{kind} output]", **(labels or {})}
    try:
        notebook = json.loads(data)
    except (ValueError, UnicodeDecodeError) as error:
        raise DocumentError(f"not a notebook: {error}") from None
    if not isinstance(notebook, dict):
        raise DocumentError("not a notebook")
    meta = notebook.get("metadata") if isinstance(notebook.get("metadata"), dict) else {}
    language = ((meta.get("kernelspec") or {}).get("language") or (meta.get("language_info") or {}).get("name")
                or meta.get("language") or "")
    cells = notebook.get("cells")
    if cells is None:
        # Format 3: cells in worksheets, code in "input".
        cells = [cell for sheet in notebook.get("worksheets") or () for cell in sheet.get("cells") or ()]
    if not isinstance(cells, list):
        raise DocumentError("not a notebook")
    parts = []
    for cell in cells:
        if not isinstance(cell, dict):
            continue
        kind = cell.get("cell_type")
        source = _text(cell.get("source", cell.get("input")))
        if kind in ("markdown", "heading"):
            level = cell.get("level")
            parts.append(("#" * int(level) + " " + source) if kind == "heading" and level else source)
        elif kind == "code":
            parts.append(_fence(source, str(cell.get("language") or language)))
            parts.extend(_outputs(cell.get("outputs") or [], labels))
        elif kind == "raw":
            parts.append(_fence(source))
    return "\n\n".join(part for part in parts if part.strip()) + "\n"
