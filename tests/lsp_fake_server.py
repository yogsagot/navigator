"""A language server for the tests: stdio JSON-RPC, stdlib only.

Every ``XXX`` in a text is an error and every ``TODO`` a warning, reported
with the text's version after each ``didOpen``/``didChange``.  A name's
definition is a line ``def NAME``, ``class NAME`` or ``NAME =``, its
references every whole-word use -- in the open texts, then in the ``.py``
files of the root folder -- and its hover a Markdown fence and a sentence.
Completion offers every function (a snippet with its parentheses) and every
other name of three letters or more, or after a ``.`` three methods; a
call's signature is its ``def`` line's, the parameter by the commas typed.
Resolving a function's completion in a file without its import adds one at
the top.  Formatting puts one blank either side of each ``=`` and drops
trailing blanks; renaming renames every whole-word use in every file; the
code actions are a quick fix for an ``XXX`` problem (an edit), *Add a TODO
above* (a command whose edit comes back as ``workspace/applyEdit``) and
*Upper-case this line* (an edit only once resolved).
What it is sent is appended, one JSON message a line, to ``$FAKE_LSP_LOG`` when that is set;
``$FAKE_LSP_ENCODING`` is the position encoding it chooses (``utf-16``
unless that says otherwise, and only if the client offered it).
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import quote, unquote, urlparse

LOG = os.environ.get("FAKE_LSP_LOG")
WANTED = os.environ.get("FAKE_LSP_ENCODING", "utf-16")
encoding = "utf-16"


def send(message: dict) -> None:
    body = json.dumps(message).encode("utf-8")
    sys.stdout.buffer.write(b"Content-Length: %d\r\n\r\n" % len(body) + body)
    sys.stdout.buffer.flush()


def receive() -> dict | None:
    length = None
    while True:
        line = sys.stdin.buffer.readline()
        if not line:
            return None
        line = line.strip()
        if not line:
            break
        name, _, value = line.partition(b":")
        if name.lower() == b"content-length":
            length = int(value)
    body = sys.stdin.buffer.read(length or 0)
    return json.loads(body)


def units(text: str) -> int:
    if encoding == "utf-32":
        return len(text)
    if encoding == "utf-8":
        return len(text.encode("utf-8"))
    return len(text.encode("utf-16-le")) // 2


def problems(text: str) -> list[dict]:
    found = []
    for number, line in enumerate(text.split("\n")):
        line = line.rstrip("\r")
        for word, severity in (("XXX", 1), ("TODO", 2)):
            start = line.find(word)
            while start >= 0:
                found.append({
                    "range": {"start": {"line": number, "character": units(line[:start])},
                              "end": {"line": number, "character": units(line[:start + len(word)])}},
                    "severity": severity, "source": "fake", "message": f"{word} found",
                })
                start = line.find(word, start + 1)
    return found


def uri_of(path: Path) -> str:
    return "file://" + quote(str(path))


def everything(texts: dict[str, str], root: Path | None) -> dict[str, str]:
    """The open texts, and the root's .py files that are not open."""
    found = dict(texts)
    if root is not None:
        for path in sorted(root.glob("*.py")):
            found.setdefault(uri_of(path), path.read_text())
    return found


def word_at(texts: dict[str, str], params: dict) -> str:
    text = texts.get(params["textDocument"]["uri"], "")
    lines = text.split("\n")
    where = params["position"]
    if where["line"] >= len(lines):
        return ""
    line, at = lines[where["line"]], where["character"]
    for match in re.finditer(r"\w+", line):
        if match.start() <= at <= match.end():
            return match.group()
    return ""


def places(texts: dict[str, str], pattern: str) -> list[dict]:
    found = []
    for uri, text in texts.items():
        for number, line in enumerate(text.split("\n")):
            for match in re.finditer(pattern, line):
                start = match.start("name")
                found.append({"uri": uri, "range": {
                    "start": {"line": number, "character": units(line[:start])},
                    "end": {"line": number, "character": units(line[:match.end("name")])}}})
    return found


def functions(texts: dict[str, str]) -> dict[str, list[str]]:
    found = {}
    for text in texts.values():
        for match in re.finditer(r"^\s*def\s+(\w+)\(([^)]*)\)", text, re.M):
            found[match.group(1)] = [p.strip() for p in match.group(2).split(",") if p.strip()]
    return found


def completion(texts: dict[str, str], params: dict) -> list[dict]:
    text = texts.get(params["textDocument"]["uri"], "")
    where = params["position"]
    line = text.split("\n")[where["line"]][:where["character"]]
    if re.search(r"\.\w*$", line):
        return [{"label": name, "detail": "method", "kind": 2} for name in ("lower", "strip", "upper")]
    known = functions(texts)
    items = [{"label": name, "insertText": f"{name}(${{1:{', '.join(args)}}})", "insertTextFormat": 2,
              "detail": f"def {name}({', '.join(args)})", "kind": 3, "sortText": f"0{name}",
              "data": {"uri": params["textDocument"]["uri"], "name": name}}
             for name, args in sorted(known.items())]
    typing = re.search(r"\w*$", line).group()  # the word being typed is no completion of itself
    words = sorted({word for t in texts.values() for word in re.findall(r"[A-Za-z_]\w{2,}", t)}
                   - set(known) - {typing})
    return items + [{"label": word, "kind": 6, "sortText": f"1{word.lower()}"} for word in words]


def signature_help(texts: dict[str, str], params: dict) -> dict | None:
    text = texts.get(params["textDocument"]["uri"], "")
    where = params["position"]
    line = text.split("\n")[where["line"]][:where["character"]]
    depth = 0
    for at in range(len(line) - 1, -1, -1):
        if line[at] == ")":
            depth += 1
        elif line[at] == "(":
            if depth == 0:
                name = re.search(r"(\w+)$", line[:at])
                args = functions(texts).get(name.group(1)) if name else None
                if args is None:
                    return None
                return {"signatures": [{"label": f"{name.group(1)}({', '.join(args)})",
                                        "documentation": "Calls it.",
                                        "parameters": [{"label": arg} for arg in args]}],
                        "activeSignature": 0, "activeParameter": line[at:].count(",")}
            depth -= 1
    return None


def resolve(texts: dict[str, str], item: dict) -> dict:
    data = item.get("data") or {}
    name, uri = data.get("name"), data.get("uri")
    if not name or uri not in texts or re.search(rf"^\s*def\s+{name}\b|import .*\b{name}\b", texts[uri], re.M):
        return item
    home = next((u for u, t in texts.items() if re.search(rf"^\s*def\s+{name}\b", t, re.M)), None)
    if home is None:
        return item
    module = Path(unquote(urlparse(home).path)).stem
    return dict(item, additionalTextEdits=[{"range": {"start": {"line": 0, "character": 0},
                                                      "end": {"line": 0, "character": 0}},
                                            "newText": f"from {module} import {name}\n"}])


def formatting(text: str, first: int = 0, last: int | None = None) -> list[dict]:
    edits = []
    for number, line in enumerate(text.split("\n")):
        if number < first or (last is not None and number > last):
            continue
        tidy = re.sub(r"(?<![=!<>])\s*=\s*(?!=)", " = ", line).rstrip()
        if tidy != line:
            edits.append({"range": {"start": {"line": number, "character": 0},
                                    "end": {"line": number, "character": units(line)}}, "newText": tidy})
    return edits


def code_actions(uri: str, texts: dict[str, str], params: dict) -> list[dict]:
    actions = []
    for diagnostic in params["context"]["diagnostics"]:
        if diagnostic.get("message") == "XXX found":
            actions.append({"title": "Replace XXX with 0", "kind": "quickfix", "isPreferred": True,
                            "diagnostics": [diagnostic],
                            "edit": {"changes": {uri: [{"range": diagnostic["range"], "newText": "0"}]}}})
    line = params["range"]["start"]["line"]
    actions.append({"title": "Add a TODO above", "kind": "refactor",
                    "command": {"title": "Add a TODO above", "command": "fake.todo", "arguments": [uri, line]}})
    actions.append({"title": "Upper-case this line", "kind": "refactor", "data": {"uri": uri, "line": line}})
    return actions


def main() -> None:
    global encoding
    texts: dict[str, str] = {}
    root: Path | None = None
    while True:
        message = receive()
        if message is None:
            return
        if LOG:
            with open(LOG, "a", encoding="utf-8") as stream:
                stream.write(json.dumps(message) + "\n")
        method = message.get("method")
        params = message.get("params") or {}
        if method == "initialize":
            root_uri = params.get("rootUri")
            root = Path(unquote(urlparse(root_uri).path)) if root_uri else None
            offered = params.get("capabilities", {}).get("general", {}).get("positionEncodings", [])
            encoding = WANTED if WANTED in offered else "utf-16"
            send({"jsonrpc": "2.0", "id": message["id"], "result": {"capabilities": {
                "positionEncoding": encoding, "textDocumentSync": {"openClose": True, "change": 1, "save": True},
                "hoverProvider": True, "definitionProvider": True, "referencesProvider": True,
                "completionProvider": {"triggerCharacters": ["."], "resolveProvider": True},
                "documentFormattingProvider": True, "documentRangeFormattingProvider": True,
                "renameProvider": {"prepareProvider": True},
                "codeActionProvider": {"resolveProvider": True},
                "executeCommandProvider": {"commands": ["fake.todo"]},
                "signatureHelpProvider": {"triggerCharacters": ["("], "retriggerCharacters": [","]},
            }}})
        elif method == "shutdown":
            send({"jsonrpc": "2.0", "id": message["id"], "result": None})
        elif method == "exit":
            return
        elif method in ("textDocument/didOpen", "textDocument/didChange"):
            document = params["textDocument"]
            uri = document["uri"]
            if method == "textDocument/didOpen":
                texts[uri] = document["text"]
            else:
                texts[uri] = params["contentChanges"][-1]["text"]
            send({"jsonrpc": "2.0", "method": "textDocument/publishDiagnostics", "params": {
                "uri": uri, "version": document["version"], "diagnostics": problems(texts[uri]),
            }})
        elif method == "textDocument/hover":
            name = word_at(texts, params)
            result = {"contents": {"kind": "markdown",
                                   "value": f"```python\n{name}\n```\n---\nThe name \\*{name}\\*."}} if name else None
            send({"jsonrpc": "2.0", "id": message["id"], "result": result})
        elif method == "textDocument/definition":
            name = re.escape(word_at(texts, params))
            found = places(everything(texts, root), rf"^\s*(?:def|class)\s+(?P<name>{name})\b") if name else []
            found += places(everything(texts, root), rf"^(?P<name>{name})\s*=") if name else []
            send({"jsonrpc": "2.0", "id": message["id"], "result": found})
        elif method == "textDocument/references":
            name = re.escape(word_at(texts, params))
            found = places(everything(texts, root), rf"\b(?P<name>{name})\b") if name else []
            send({"jsonrpc": "2.0", "id": message["id"], "result": found})
        elif method == "textDocument/completion":
            everything_open = everything(texts, root)
            send({"jsonrpc": "2.0", "id": message["id"], "result": {
                "isIncomplete": False, "items": completion(everything_open | texts, params)}})
        elif method == "textDocument/signatureHelp":
            send({"jsonrpc": "2.0", "id": message["id"], "result": signature_help(everything(texts, root), params)})
        elif method == "completionItem/resolve":
            send({"jsonrpc": "2.0", "id": message["id"], "result": resolve(everything(texts, root), params)})
        elif method == "textDocument/formatting":
            send({"jsonrpc": "2.0", "id": message["id"], "result": formatting(texts[params["textDocument"]["uri"]])})
        elif method == "textDocument/rangeFormatting":
            span = params["range"]
            send({"jsonrpc": "2.0", "id": message["id"], "result": formatting(
                texts[params["textDocument"]["uri"]], span["start"]["line"], span["end"]["line"])})
        elif method == "textDocument/prepareRename":
            name = word_at(texts, params)
            line = texts[params["textDocument"]["uri"]].split("\n")[params["position"]["line"]]
            start = next((m.start() for m in re.finditer(r"\w+", line) if m.group() == name), 0)
            result = {"range": {"start": {"line": params["position"]["line"], "character": start},
                                "end": {"line": params["position"]["line"], "character": start + len(name)}},
                      "placeholder": name} if name and not name[0].isdigit() else None
            send({"jsonrpc": "2.0", "id": message["id"], "result": result})
        elif method == "textDocument/rename":
            name = re.escape(word_at(texts, params))
            changes: dict[str, list] = {}
            for place in places(everything(texts, root), rf"\b(?P<name>{name})\b"):
                changes.setdefault(place["uri"], []).append({"range": place["range"], "newText": params["newName"]})
            send({"jsonrpc": "2.0", "id": message["id"], "result": {"changes": changes}})
        elif method == "textDocument/codeAction":
            uri = params["textDocument"]["uri"]
            send({"jsonrpc": "2.0", "id": message["id"], "result": code_actions(uri, texts, params)})
        elif method == "codeAction/resolve":
            data = params.get("data") or {}
            line = texts[data["uri"]].split("\n")[data["line"]]
            send({"jsonrpc": "2.0", "id": message["id"], "result": dict(params, edit={"changes": {data["uri"]: [
                {"range": {"start": {"line": data["line"], "character": 0},
                           "end": {"line": data["line"], "character": units(line)}}, "newText": line.upper()}]}})})
        elif method == "workspace/executeCommand":
            uri, line = params["arguments"]
            send({"jsonrpc": "2.0", "id": "apply-1", "method": "workspace/applyEdit", "params": {"edit": {
                "changes": {uri: [{"range": {"start": {"line": line, "character": 0},
                                             "end": {"line": line, "character": 0}}, "newText": "# TODO\n"}]}}}})
            send({"jsonrpc": "2.0", "id": message["id"], "result": None})
        elif "id" in message and method is None:
            pass  # an answer to the server's own request (applyEdit): logged above
        elif "id" in message:
            send({"jsonrpc": "2.0", "id": message["id"], "result": None})


if __name__ == "__main__":
    main()
