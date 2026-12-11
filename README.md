# Navigator

**DOS Navigator, the two-panel file manager, recreated faithfully for modern POSIX terminals.**

Navigator (`nav`) brings back the desktop of overlapping windows from 1990s DOS Navigator, over a console that is
always there behind it (`Ctrl+O`). Its menus, panels, viewer, editor, dialogs, key bindings and colour palettes are
transcribed from the original Pascal source. Around that core it reaches what a file manager needs today: servers over
SSH, phones and everything the desktop mounts, archives of every common kind, pictures, and sixty-three languages --
and [plugins](#plugins) for cloud storage, containers, git and much more.

<!-- screenshot:begin -->
![Navigator, 80x24](https://raw.githubusercontent.com/yogsagot/navigator/master/docs/screenshot.svg)

<details><summary>The same screen, as text</summary>

```text
  ≡  File  Disk  Utilities  Panel  Manager  Options  Window                12:34
┌─[■]───────────── . ──────────────────┐┌──────────────── src ─────────────[↕]─┐
│/bin                               DIR││/..                            UP--DIR│
│/docs        ╔═[■]═════════════════ About ══════════════════════╗          DIR│
│/src         ║                                                  ║          DIR│
│/tests       ║                    Navigator                     ║          DIR│
│ .gitignore  ║                  Version 0.0.4                   ║            0│
│ config.nss  ║                                                  ║          13K│
│ LICENSE     ║ A recreation of the DOS Navigator two-panel file ║           9K│
│ Makefile    ║           manager for POSIX terminals            ║          18K│
│ navigator.lo║                                                  ║          22K│
│ pyproject.to║   Juris Krumgolds <juris.krumgolds@gmail.com>    ║             │
│ README.md   ║                   License: MIT                   ║             │
│ setup.cfg   ║                                                  ║             │
│             ║      https://github.com/yogsagot/navigator       ║             │
│             ║                                                  ║             │
│             ║                   ▶   OK   ◀▄                    ║             │
├─────────────║                    ▀▀▀▀▀▀▀▀▀▀                    ║─────────────┤
│ bin        <║                                                  ║12-1999 23:59│
│          No ╚══════════════════════════════════════════════════╝ed           │
│            384G free on /            ││            384G free on /            │
└──────────────────────────────────────┘└──────────────────────────────────────┘
juris@juris-dev:~/development/navigator$
 F1 Help  F2 User  F3 View  F4 Edit  F5 Copy  F6 Ren  F7 MkDir  F8 Del  F10 Menu
```

</details>
<!-- screenshot:end -->

<!-- Install: hidden until the first release is deployed; remove this comment's markers to show it.

## Install

Navigator needs Python 3.12 or later, on Linux or another POSIX system.

```sh
pipx install navigator-fm        # or: pip install navigator-fm
nav
```

**Debian 13+, Ubuntu 24.04+**: a signed apt repository keeps it up to date.

```sh
sudo install -m 0755 -d /usr/share/keyrings
sudo curl -fsSL -o /usr/share/keyrings/navigator-fm-archive-keyring.gpg \
    https://yogsagot.github.io/navigator/navigator-fm-archive-keyring.gpg

sudo tee /etc/apt/sources.list.d/navigator-fm.sources > /dev/null <<'EOF'
Types: deb
URIs: https://yogsagot.github.io/navigator/deb
Suites: stable
Components: main
Architectures: all amd64 arm64
Signed-By: /usr/share/keyrings/navigator-fm-archive-keyring.gpg
EOF

sudo apt update && sudo apt install navigator-fm
```

**Fedora 39+, RHEL/Alma/Rocky 10+**: a signed dnf repository.

```sh
sudo rpm --import https://yogsagot.github.io/navigator/navigator-fm-archive-keyring.asc

sudo tee /etc/yum.repos.d/navigator-fm.repo > /dev/null <<'EOF'
[navigator-fm]
name=Navigator file manager
baseurl=https://yogsagot.github.io/navigator/rpm
enabled=1
gpgcheck=1
repo_gpgcheck=1
gpgkey=https://yogsagot.github.io/navigator/navigator-fm-archive-keyring.asc
EOF

sudo dnf install navigator-fm
```

Every run-time dependency is pure Python. Three optional extras add more:

| Extra | Adds |
|---|---|
| `navigator-fm[sftp]` | SSH/SFTP connections (paramiko) |
| `navigator-fm[keyring]` | Saving passwords in the desktop keyring |
| `navigator-fm[images]` | Every kind of picture in the viewer on kitty and sixel terminals (Pillow) |

Some features use programs you may already have: 7-Zip, `unrar`, `unsquashfs`, `zstd`, `ffprobe`, `gio` or KDE's `kioclient`. A menu entry that needs a missing program is greyed,
and it names what to install.

-->

## Quick start

```sh
nav                              # both panels on the current directory
nav ~/src /tmp                   # left and right
nav -e notes.txt                 # open a file in the editor at the start
nav sftp://user@host/var/log     # a side on a server
nav --theme nord                 # one of 25 colour schemes; --list-themes names them
```

| Key | What it does |
|---|---|
| `Tab` | Switch between the panels |
| `Enter` | Go into a directory or archive, or open a file |
| `F3` / `F4` | View / edit the file |
| `F5` / `F6` | Copy / rename or move |
| `F7` / `F8` | Make a directory / erase |
| `F10` | DOS Navigator's menu, with every command and its key |
| `Alt+Shift+P` | Find any command by typing part of its name |
| `Ctrl+O` | Show the console behind the windows |
| `F1` | Help on whatever you are doing |
| `Alt+X` | Quit |

Typing goes to the command line, and `Enter` runs the command in your own shell. Copy and paste depend on your
terminal and a clipboard tool; [Copy and paste](https://github.com/yogsagot/navigator/blob/master/docs/en/clipboard.md)
explains how to set them up.

## What it does

**[Panels](https://github.com/yogsagot/navigator/blob/master/docs/en/panels.md)**: brief, detailed and list views;
Miller columns with a preview (`Alt+F12`); quick view (`Ctrl+Q`) and the information panel; tagging, quick search,
filters and masks; find file with replace in files; find duplicates; panelize; directory history and bookmarks;
[directory trees](https://github.com/yogsagot/navigator/blob/master/docs/en/trees.md). Panels refresh when the directory changes on disk.

**[File operations](https://github.com/yogsagot/navigator/blob/master/docs/en/file-operations.md)**: copy, move,
rename and multi-rename, symbolic and hard links, and erase, all run in the background with `Ctrl+Z` undo; the
freedesktop Trash; attributes with ACLs, extended attributes and file flags; split and combine; UU encoding;
checksums; text encoding conversion. A step refused for lack of permission can be
[done again as root](https://github.com/yogsagot/navigator/blob/master/docs/en/as-root.md) through sudo or pkexec.

**[Places other than the disk](https://github.com/yogsagot/navigator/blob/master/docs/en/drives.md)**: a panel can
show:

- [archives](https://github.com/yogsagot/navigator/blob/master/docs/en/archives.md), entered with `Enter`: ZIP, TAR
  in every compression, 7Z, RAR, Debian and RPM packages, CPIO, SquashFS and AppImages
- servers over SFTP, with a
  [link manager](https://github.com/yogsagot/navigator/blob/master/docs/en/connections.md), saved links, host-key
  checks and port forwards
- whatever GVfs or KDE's KIO reach (MTP phones, WebDAV and others); volumes can be mounted and ejected, and disk
  images attached

- the freedesktop Trash

`Utilities > Remote shell` opens a shell on the server.

**[Viewer](https://github.com/yogsagot/navigator/blob/master/docs/en/viewer.md)** (`F3`): text, hex and dump views,
wrapping, code pages, and regex search on a background thread. It shows Markdown and HTML as
laid-out pages, and JSON, YAML, TOML and XML as a collapsible data tree. dBase, SQLite and CSV files open as tables.
On kitty and sixel terminals it draws pictures as pictures.

**[Editor](https://github.com/yogsagot/navigator/blob/master/docs/en/editor.md)** (`F4`): DOS Navigator's editor,
with WordStar block keys, find and replace, margins, syntax highlighting for hundreds of languages, and
[macros](https://github.com/yogsagot/navigator/blob/master/docs/en/macros.md). Files
round-trip byte for byte.

**[Console and command line](https://github.com/yogsagot/navigator/blob/master/docs/en/console.md)**: one shell lives
on through the whole session, so `cd`, variables and aliases persist. It has Tab completion, command and directory
histories (atuin too), commands in windows of their own, and scrollback behind the panels.

**[Compare](https://github.com/yogsagot/navigator/blob/master/docs/en/compare.md)**: compare two directories and
synchronize them recursively, or compare two files side by side.

**[Utilities](https://github.com/yogsagot/navigator/blob/master/docs/en/utilities.md)**: a
[calculator](https://github.com/yogsagot/navigator/blob/master/docs/en/calculator.md) with DN's classic face and
simple, scientific and programmer's faces; a calendar in many calendar systems; a character table; SmartPad; the
environment editor; and DOS Navigator's own falling-blocks
[game](https://github.com/yogsagot/navigator/blob/master/docs/en/game.md).

**[Windows](https://github.com/yogsagot/navigator/blob/master/docs/en/windows.md)**: overlapping, movable,
resizable windows with a window list, tile and cascade. You can open several file managers, viewers and editors,
save the desktop and restore it. Mouse support throughout.

**[Make it yours](https://github.com/yogsagot/navigator/blob/master/docs/en/customizing.md)**:

- 25 colour schemes: eleven decoded from DOS Navigator's own palettes, and fourteen modern ones (ember, nord,
  gruvbox, tokyo-night, one-dark, kanagawa, phosphor, paper, solarized-light, catppuccin-latte, sepia...), each
  editable in *Options > Colors*
- every key rebindable, with default, WordStar, DN 1.51 and Emacs sets
- an F2 [user menu and file associations](https://github.com/yogsagot/navigator/blob/master/docs/en/user-menu.md)
- ASCII, Unicode or Nerd Font glyphs, with file-type icons
- [settings](https://github.com/yogsagot/navigator/blob/master/docs/en/settings.md) for nearly everything

**Languages**: the interface speaks sixty-three languages, and Help is written in English, Latvian, Russian,
Hebrew, Arabic, Japanese, Chinese, German, French, Spanish, Portuguese, Italian, Korean, Traditional Chinese, Ukrainian, Polish, Turkish, Dutch, Indonesian, Vietnamese, Thai, Hindi, Bengali, Persian, Urdu, Czech, Swedish, Romanian, Hungarian, Greek, Danish, Finnish, Norwegian Bokmål, Slovak, Bulgarian, Croatian, Serbian, Slovenian, Lithuanian, Estonian, Catalan, Malay, Filipino, Swahili, Azerbaijani, Uzbek, Kazakh, Georgian, Armenian, Belarusian, Galician, Basque, Albanian, Icelandic, Macedonian, Kyrgyz, Turkmen, Tajik, Mongolian, Kurdish, Nepali, Dari and Latgalian. Hebrew, Arabic, Persian, Dari and Urdu mirror the whole screen right to left.

## Gallery

<table>
<tr>
<td width="50%"><img src="https://raw.githubusercontent.com/yogsagot/navigator/master/docs/en/shots/miller.svg" alt="Miller columns with a preview of the file under the cursor"><br>Miller columns (<code>Alt+F12</code>)</td>
<td width="50%"><img src="https://raw.githubusercontent.com/yogsagot/navigator/master/docs/en/shots/editor.svg" alt="The editor on a Python file, the text coloured"><br>The editor (<code>F4</code>)</td>
</tr>
<tr>
<td><img src="https://raw.githubusercontent.com/yogsagot/navigator/master/docs/en/shots/viewer.svg" alt="The viewer showing a text file"><br>The viewer (<code>F3</code>)</td>
<td><img src="https://raw.githubusercontent.com/yogsagot/navigator/master/docs/en/shots/compare-files.svg" alt="Two files compared side by side"><br>Compare files</td>
</tr>
<tr>
<td><img src="https://raw.githubusercontent.com/yogsagot/navigator/master/docs/en/shots/link-manager.svg" alt="The link manager listing saved SSH connections"><br>The link manager (<code>Alt+F11</code>)</td>
<td><img src="https://raw.githubusercontent.com/yogsagot/navigator/master/docs/en/shots/calculator-scientific.svg" alt="The scientific calculator"><br>The calculator (<code>Ctrl+F6</code>)</td>
</tr>
<tr>
<td><img src="https://raw.githubusercontent.com/yogsagot/navigator/master/docs/en/shots/info-panel.svg" alt="The information panel: the directory, the file under the cursor, the disk and the memory"><br>The information panel (<code>Ctrl+L</code>)</td>
<td><img src="https://raw.githubusercontent.com/yogsagot/navigator/master/docs/screenshot-zh.svg" alt="Navigator's desktop in Chinese"><br>The same desktop in Chinese</td>
</tr>
</table>

## Help

`F1` opens a help window on whatever you are doing. Its pages are Markdown files you can also read here:
[docs/en](https://github.com/yogsagot/navigator/blob/master/docs/en/README.md).

## Plugins

Navigator loads plugins: Python packages with a `plugin.toml`, installed with a `navigator.plugins` entry point or
placed in `~/.config/navigator/plugins/`. A plugin can add commands, menu items, keys, windows, settings and Settings pages, watch
or refuse copies, moves and erases, and teach Navigator new connections, archive formats, viewers and panel columns. One
that fails is logged and left out; `nav --no-plugins` starts without any.
[PLUGINS.md](https://github.com/yogsagot/navigator/blob/master/PLUGINS.md) is the guide, and
[examples/plugins/protect](https://github.com/yogsagot/navigator/blob/master/examples/plugins/protect/navigator_plugin_protect/__init__.py) a
working example.

### Navigator's own plugins

These are written alongside Navigator, in [`plugins/`](https://github.com/yogsagot/navigator/tree/master/plugins), but
are not part of the `navigator-fm` package, its `.deb` or its `.rpm`. Install one with `nav plugin install ID`, or
from *Options > Plugins > Catalogue*; it is there from the next start.

| Area | Plugins |
|---|---|
| Places | `ftp` (FTP/FTPS), `smb` (Windows and Samba shares), `s3` (Amazon S3 and compatible), `rclone` (Google Drive, OneDrive, Dropbox and seventy more), `containers` (Docker, Podman, Android over adb), `k8s` (Kubernetes pods), `httpindex` (web directory listings), `backups` (restic, borg), `snapshots` (snapper, Timeshift, ZFS), `vaults` (gocryptfs, CryFS, VeraCrypt), `packages` (`pkg://`), `mail` (`.eml`, `.mbox`) |
| Files | `encryption` (GnuPG, age), `dirsizes` (ncdu's directory sizes), `tags` (Dolphin's tags), `photos` (EXIF, rename by date), `music` (song tags), `pdftools` (merge, split, rotate PDFs), `share` (a web share with a QR code) |
| Viewer | `documents` (EPUB, Word, OpenDocument, FictionBook, notebooks, reStructuredText, PDF), `binaries` (ELF, PE, Mach-O), `preview` (the editor's split preview of Markdown and HTML) |
| Development | `git` (log, commit, branches), `vcs` (Mercurial, Subversion, Jujutsu status), `projects` (File > Projects: a folder's tree beside the editor, its files in tabs), `lsp` (language servers in the editor: problems, go to definition, completion, rename), `api` (an HTTP API client in Bruno's manner: `.bru` collections, environments, history; Postman, OpenAPI and cURL imported) |
| System | `processes` (process list, system monitor), `services` (systemd, OpenRC, runit, SysVinit), `cron` (cron jobs and timers), `player` (music through mpv) |
| Other | `irc` (an IRC client in mIRC's manner: a tab for each channel, SASL, logs, DCC transfers), `assistant` (Claude explains files and writes commands), games: `fifteen`, `snake`, `mines`, `sudoku`, `reversi`, `klondike` |

## How it's built

Navigator is pure Python in three layers, each depending only on the one below:

- **navkit** is the application core: one asyncio loop, the tty with the kitty keyboard protocol and mouse, a
  diffing screen renderer, reactive attributes, widgets, focus and commands, a CSS-like `.nss` stylesheet engine,
  a SQLite model layer, and the console that runs programs on a pty it owns (through pyte).
- **navml** is a markup language for widgets (`.nml`: QML's architecture with Kivy's indented syntax), compiled to
  Python by `python -m navml build`, and a Turbo Vision-style widget library: windows, dialogs, menus, controls,
  layouts, trees and histories.
- **navigator** is the file manager built on them.

## Development

```sh
python3.12 -m venv venv
./venv/bin/pip install -r requirements.txt -r requirements-dev.txt
./venv/bin/python -m navigator                              # run from the checkout
./venv/bin/python -m pytest                                 # the test suite
./venv/bin/python -m navml build navkit navml navigator     # regenerate code after editing any .nml (--check verifies)
./venv/bin/python tools/screenshot.py                       # repaint the screenshots
```

`CLAUDE.md` and the skills under `.claude/skills/` describe every subsystem and the rules a change must keep.

## License

MIT. DOS Navigator was created by RIT Research Labs; Navigator is an independent recreation and is not affiliated
with them.
