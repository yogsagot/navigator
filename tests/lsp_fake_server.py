"""A language server for the tests: stdio JSON-RPC, stdlib only.

Every ``XXX`` in a text is an error and every ``TODO`` a warning, reported
with the text's version after each ``didOpen``/``didChange``.  What it is sent
is appended, one JSON message a line, to ``$FAKE_LSP_LOG`` when that is set;
``$FAKE_LSP_ENCODING`` is the position encoding it chooses (``utf-16``
unless that says otherwise, and only if the client offered it).
"""

from __future__ import annotations

import json
import os
import sys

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


def main() -> None:
    global encoding
    texts: dict[str, str] = {}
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
            offered = params.get("capabilities", {}).get("general", {}).get("positionEncodings", [])
            encoding = WANTED if WANTED in offered else "utf-16"
            send({"jsonrpc": "2.0", "id": message["id"], "result": {"capabilities": {
                "positionEncoding": encoding, "textDocumentSync": {"openClose": True, "change": 1, "save": True},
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
        elif "id" in message:
            send({"jsonrpc": "2.0", "id": message["id"], "result": None})


if __name__ == "__main__":
    main()
