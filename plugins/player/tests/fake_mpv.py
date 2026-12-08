"""A stand-in for ``mpv --idle``: serves its JSON IPC on the socket named by ``--input-ipc-server``, keeps a
playlist, sends ``property-change`` for what is observed, and logs each command to ``$FAKE_MPV_LOG``."""

from __future__ import annotations

import json
import os
import socket
import sys
import threading

args = sys.argv[1:]
path = next(a.split("=", 1)[1] for a in args if a.startswith("--input-ipc-server="))
log = os.environ["FAKE_MPV_LOG"]
with open(log, "a") as stream:
    stream.write(json.dumps({"argv": args}) + "\n")

state = {"playlist": [], "playlist-pos": -1, "pause": False, "time-pos": None, "duration": None,
         "volume": 100.0, "media-title": None, "idle-active": True}
observers: dict = {}
lock = threading.Lock()
done = threading.Event()


def playlist():
    return [{"filename": f, "current": i == state["playlist-pos"]} for i, f in enumerate(state["files"])]


state["files"] = []


def play(index):
    if 0 <= index < len(state["files"]):
        state.update({"playlist-pos": index, "idle-active": False, "time-pos": 0.0, "duration": 200.0,
                      "media-title": os.path.basename(state["files"][index])})
    else:
        state.update({"playlist-pos": -1, "idle-active": True, "time-pos": None, "media-title": None})


def run(words):
    name, rest = words[0], words[1:]
    if name == "loadfile":
        mode = rest[1] if len(rest) > 1 else "replace"
        if mode == "replace":
            state["files"] = [rest[0]]
            play(0)
        else:
            state["files"].append(rest[0])
            if state["idle-active"]:
                play(len(state["files"]) - 1)
    elif name == "set_property":
        state[rest[0]] = rest[1]
    elif name == "cycle":
        state[rest[0]] = not state[rest[0]]
    elif name == "add":
        state[rest[0]] = state[rest[0]] + rest[1]
    elif name == "playlist-next":
        if state["playlist-pos"] + 1 >= len(state["files"]):
            return "error running command"
        play(state["playlist-pos"] + 1)
    elif name == "playlist-prev":
        play(max(0, state["playlist-pos"] - 1))
    elif name == "playlist-play-index":
        play(rest[0])
    elif name == "playlist-remove":
        index = rest[0]
        del state["files"][index]
        if index == state["playlist-pos"]:
            play(index if index < len(state["files"]) else -1)
        elif index < state["playlist-pos"]:
            state["playlist-pos"] -= 1
    elif name == "seek":
        state["time-pos"] = (state["time-pos"] or 0.0) + rest[0]
    elif name == "stop":
        state["files"] = []
        play(-1)
    elif name == "quit":
        done.set()
    elif name != "observe_property":
        return "invalid parameter"
    state["playlist"] = playlist()
    return "success"


def serve(conn):
    buffer = b""
    sent = {}
    while not done.is_set():
        try:
            data = conn.recv(65536)
        except OSError:
            break
        if not data:
            break
        buffer += data
        while b"\n" in buffer:
            line, buffer = buffer.split(b"\n", 1)
            message = json.loads(line)
            words = message["command"]
            with open(log, "a") as stream:
                stream.write(json.dumps({"command": words}) + "\n")
            with lock:
                error = run(words)
                if words[0] == "observe_property":
                    observers[words[2]] = True
                reply = {"request_id": message.get("request_id"), "error": error, "data": None}
                out = [reply]
                for prop in observers:
                    if sent.get(prop, object()) != state.get(prop):
                        sent[prop] = state.get(prop)
                        out.append({"event": "property-change", "name": prop, "data": state.get(prop)})
            conn.sendall(b"".join(json.dumps(m).encode() + b"\n" for m in out))
    conn.close()


server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
server.bind(path)
server.listen()
server.settimeout(0.2)
while not done.is_set():
    try:
        conn, _ = server.accept()
    except socket.timeout:
        continue
    threading.Thread(target=serve, args=(conn,), daemon=True).start()
server.close()
os.unlink(path)
