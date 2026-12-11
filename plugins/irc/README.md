# IRC client for Navigator

A Navigator plugin for talking on IRC as mIRC does: a window for each network with a tab for its status and each
channel and query, a channel's members beside its lines, a line to type in with history and `Tab` completion, mIRC's
colours, highlights that ring and notify, SASL and NickServ logins with the passwords in the desktop's keyring,
each tab's lines logged and read back when it opens again, and DCC file transfers and chats -- a file sent straight
from a panel's right-click menu. Its user's manual is
[navigator_plugin_irc/docs/en/README.md](navigator_plugin_irc/docs/en/README.md), F1's page under *Plugins* once it is
installed.

It needs nothing beyond Navigator: the protocol is its own, on `asyncio` streams. It is **not** part of Navigator's own
packages; users install it from the plugin index:

```
nav plugin install irc
```

## Working on it

From Navigator's repository root, with its virtual environment:

```
nav --plugin-dev plugins/irc                      # Navigator with it loaded from here
nav plugin check plugins/irc                      # what would keep it out of Navigator or the index
python -m pytest -o addopts="" plugins/irc/tests  # its tests, against an IRC server they script themselves
```

After editing its `.nml`, in `plugins/irc`: `PYTHONPATH=.:../.. ../../venv/bin/python -m navml build
navigator_plugin_irc`. Its Help picture: `./venv/bin/python tools/screenshot.py --only irc-channel`, from
`screenshots.py`. The tests' server is `tests/fakeserver.py`: a test sends what a server would and waits for what the
client sends; TLS is tested with a certificate `openssl` makes (skipped without it).

| Module | What it is |
|---|---|
| `__init__.py` | The plugin: settings, the menu, the commands, the panel's *Send by IRC DCC*, the window kind |
| `protocol.py` | The IRC line: IRCv3 tags, CTCP, casemapping, `005`'s tokens, long text split |
| `formatting.py` | mIRC's bold and colour codes as styled runs, URLs as links; `%B`-style marks typed |
| `commands.py` | What is typed (`/join`, `/me`...) as actions |
| `networks.py` | The networks in `networks.toml`, their passwords in the keyring |
| `session.py` | One network's connection on the loop: CAP, SASL, NickServ, PING, pacing, connecting again; events |
| `buffers.py`, `log_view.py`, `nick_list.py` | A tab's state, history and completion; its lines laid out; its members |
| `logs.py` | Each tab's log written on a thread, and read back |
| `dcc.py`, `transfers.py`, `transfer_list.py` | DCC offers, transfers on threads, chats; carried out by the window |
| `clients.py`, `actions.py`, `settings.py` | Opening a network's window and its boxes; the commands; `[plugin_irc]` |
| `irc_window/`, `connect_dialog/`, `networks_dialog/`, `network_dialog/`, `transfers_window/`, `settings_page/` | The windows and boxes |
