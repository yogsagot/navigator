# IRC client

![An IRC network's window: a tab for its status, each channel and each query, a channel's lines with its members beside them, and the line to type in](shots/irc-channel.svg)

The IRC client talks on IRC as mIRC does: a window for each network, with a tab for the network's status and one
for each channel and each private conversation (a *query*). A channel's members are listed beside its lines, and
what is typed in the line at the bottom is said in the tab shown, or carried out when it is a `/command`.
*Utilities > Plugins > IRC client* has:

| Entry | What it does |
|---|---|
| *Connect...* | A network kept, or a server typed in (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) with the nick to take |
| *Networks...* | The networks kept: their servers, nicks, passwords and the channels they join |
| *Transfers* | The files received and sent by DCC, how far each is or how it ended |

A network already open is brought forward rather than opened again. A server typed in without a port is reached
with TLS on 6697; `+` before a port asks for TLS on it, and 6697 and 7000 always have it.

## The IRC window

The tabs are on the top line: the network's status first, then the channels and queries in the order they opened.
A tab with something new in it is marked; a channel the client is no longer in is shown in brackets. The line
under the tabs is the channel's topic, or the server and its lag in the status.

| Key | What it does |
|---|---|
| `Enter` | Say what is typed, or carry out the `/command` |
| `Up`, `Down` | What was typed in this tab before |
| `Tab` | Complete the word before the cursor: a nick (those who spoke last first; at the start of the line followed by `: `), a `#channel` or a `/command`. `Tab` again offers the next |
| `PgUp`, `PgDn` | Scroll the lines; scrolled up, what arrives is counted at the bottom right |
| `Ctrl+End` | Back to the newest line |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | The next tab, the one before |
| `Alt+1`...`Alt+9` | The tab of that number |
| `Ctrl+W` | Close the tab: a channel is left, a query forgotten; on the status, the window is closed |

Each tab keeps what was half typed in it. The window's *IRC* menu has *Join...*, *Open query...*, *Nick...*, *Away*,
*Channel list*, the tabs, *Query nick* and *Whois nick* for the nick under the list's cursor, *Reconnect*,
*Disconnect* and *Close*; `Enter` on a nick in the list opens a query with them. Closing a connected window asks
first, then leaves the network with the quit message.

A line not starting with `/` is said to the tab. These commands are the client's own; any other is sent to the
server as it is typed (`/knock #channel` is `KNOCK #channel`), and `//text` says the text, slash and all.

| Command | What it does |
|---|---|
| `/join #channel [key]` | Join a channel (`#` may be left out); several with commas |
| `/part [#channel] [reason]` | Leave the channel |
| `/msg nick text`, `/query nick [text]` | Say something privately; `/query` opens its tab |
| `/me text` | An action: *\* me waves* |
| `/notice target text`, `/ctcp nick command` | A notice, a CTCP query (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Change the nick |
| `/topic [text]` | Show or set the channel's topic |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Kick, ban (a nick is made `nick!*@*`), both |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Give or take `@` and `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Modes; an invitation |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Who someone is; who is in a channel; the server's channels |
| `/away [text]`, `/back` | Away with a message, and back |
| `/dcc send nick [file]`, `/dcc chat nick` | A file sent, a chat offered (see *DCC* below) |
| `/clear`, `/close` | Empty the tab (here, not its log); close it |
| `/quit [reason]` | Leave the network; the window stays |
| `/raw line` | Send a line to the server as it is |

Bold and colours sent by others are shown as mIRC shows them (the *Show mIRC colours* setting turns them off). To
send them, type `%B` for bold, `%C` and a colour number for colour (`%C4red`), `%I` italic, `%U` underline, `%R`
reverse, `%O` to end them all, and `%%` for a percent sign: `Ctrl+B` and `Ctrl+K` are Navigator's own keys.

A line naming the nick, or one of the *Highlight words*, is a highlight: it is painted so, its tab is marked, the
terminal's bell rings, and while the terminal is not in front a desktop notification says it. A private message
counts as one.

## Networks

*Networks...* lists the networks kept, in `networks.toml` in the plugin's data directory
(`~/.local/share/navigator/plugin-data/irc/`). *Add...* and *Edit...* open one network:

- *Servers*: tried in turn, a comma between them, written as *Connect...* takes them.
- *Nick* and *Alternate nicks*: the nick taken, and those tried when it is taken (then the nick with `_` added).
  Left empty, the nick is the *Nick* setting's.
- *User name*, *Real name*: what `WHOIS` shows.
- *SASL*: logging in to the network's services before joining anything -- *PLAIN* with the *Account* (else the
  nick) and its password, or *EXTERNAL* with the client *Certificate* (a PEM file with its key, which TLS also
  presents).
- The *Server*, *SASL* and *NickServ* passwords: kept in the desktop's keyring, never in the file. Without a keyring
  nothing is kept, and the SASL and NickServ passwords are asked for when the network is connected to.
- *Auto-join*: the channels joined once connected, a comma between them; `#channel key` for one with a key.
- *Commands*: typed once connected, before joining: `/mode me +x; /msg HostServ ON`, a `;` between them.
- *Identify to NickServ*: `IDENTIFY` sent to NickServ once connected, for a network without SASL.
- *Connect at start*: connected to when Navigator starts (with the *Connect at start* setting on).

A connection that drops is made again, after a wait that grows each time, and the channels that were joined are
joined again. A server quiet for two minutes is asked whether it is there; quiet two minutes more, it is left and
connected to again. What is sent goes out at the server's pace, so a long paste is not taken for flooding.

*Options > Save desktop* keeps each network's window and its tabs: loading the desktop connects again and joins the
channels again.

## Logs

Each tab's lines are written to `logs/NETWORK/TAB/YYYY-MM-DD.log` in the plugin's data directory, as plain text a
line each -- `12:00:05 <ada> morning all` -- which `F3` shows. When a tab opens again, its last lines are read back
from its logs, above a *Lines from the log* line. *Log each tab* turns the logs off.

## DCC

DCC sends files, and chats, directly between two clients, without the server.

- A file offered is asked about, with its name and size. Accepted, it goes into *Download directory* -- else the
  desktop's download directory, else `downloads` in the plugin's data directory --, under a name of its own when
  one is there already; when a shorter file of that name is there, the rest of it is asked for.
- `/dcc send nick file`, or *Send by IRC DCC...* on a file in a panel's right-click menu, offers a file;
  `/dcc send nick` alone asks which, the file under the panel's cursor offered first.
- `/dcc chat nick`, or a chat offered and accepted, opens a tab named `=nick`, where what is typed goes straight to
  them.
- *Transfers* lists every transfer: received (`<-`) or sent (`->`), how much of it, how fast, or how it ended. `Del`
  cancels the one under the cursor.

Behind a router, the other client has to reach this one: set *DCC ports* (`5000-5010`) and forward them to this
computer, and *DCC address* to the address the outside sees.

## Settings

*Options > Settings > IRC client* has the default *Nick* and *Real name*, the *Quit message*, the *Highlight words*
(a comma between them), how each line's time is shown (*Time shown as*, as `%H:%M`; empty for none), how many
lines each tab keeps, and the switches: *Show mIRC colours*, *Bell on a highlight*, *Notify on a highlight*, *Log
each tab* and *Connect at start*; and DCC's *Download directory*, *DCC ports* and *DCC address*.
