# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository. It holds what
every task needs. **Everything about one subsystem is a project skill** under `.claude/skills/`, loaded when the task
touches it: the skill's `SKILL.md` has the rules and gotchas, and its `reference/` holds the design rationale that used
to be `navml/DESIGN.md` and `navkit/DESIGN.md` (both now indexes of their old headings, so a citation such as
*Section* in `navml/DESIGN.md` is found by searching the index).

## What this is

Navigator is a faithful recreation of the DOS Navigator two-panel file manager for modern POSIX terminals: a desktop of
overlapping windows over an always-present console (Ctrl+O), DN's menu, panels, viewer (F3), editor (F4), copy/move/
link/erase/attributes, trees, history and dialogs, transcribed from the original Pascal source and its palettes. It is
layered in three parts, each depending only on the one below:

- **`navkit/`** -- the application core: the one asyncio loop, the tty, the screen buffer and diffing renderer,
  reactive attributes, `Widget`, focus/events/commands, the `.nss` stylesheet engine, and the console that runs child
  programs on a pty it owns. No knowledge of a widget library.
- **`navml/`** -- the `.nml` markup language (QML's architecture, Kivy's syntax), its parser and code generator
  (`python -m navml build`), and a Turbo Vision-style widget library (`navml/widgets/`: dialogs, layouts, menus,
  windows, trees, history).
- **`navigator/`** (command `nav`) -- the file manager. `navigator/__main__.py` is the command line and the `Navigator`
  application; `navigator/widgets/` the screens, grouped by purpose (`shell/`, `manager/`, `file_ops/`, `tree/`,
  `viewer/`, `editor/`, `about_dialog/`); `navigator/styles/` the `.nss` assets. `settings.py` and `commands.py` sit
  beside `__main__.py`; every model lives under `navigator/lib/`, grouped by purpose: `viewer/` (F3's model,
  `dbf.py`), `editor/` (F4's model), `highlight/` (syntax highlighting, the `.nml`/`.nss` lexers),
  `file_ops/` (copy, erase, attributes, links, UU, find, compare), `system/` (`subshell.py`, `job.py`, `progress.py`,
  disks, memory, printing), `config/` (key bindings, associations, user menu, bookmarks, desktop, file history,
  language), `appearance/` (`scheme.py` the stylesheet loader, palette, file types, icons, savers) and `utilities/`
  (calculator, SmartPad, the game, About).

**The widgets are not in `__main__.py`** because that module is already in `sys.modules` as `__main__`, and
`from navigator.__main__ import Panel` would import a second copy with a second `Panel` class. A widget a document
names has to be importable by its own name.

Drives (`navigator/lib/drives/`, DN's `TDrive`) put a panel on the disk, on a server over SFTP (Utilities > Link >
SSH (SFTP), Alt+F11), through commands run somewhere else (`navigator/lib/drives/execdrive.py`, the base the
`containers` and `k8s` plugins' drives build on), on a plugin's protocol (FTP, SMB, S3, rclone, containers...: each
listed under Utilities > Link through `register_scheme`, its link manager the generic one read through a
`sessions.LinkForm`), anywhere the desktop's GVfs or KDE's KIO reaches (GVfs/KIO link:
`mtp://`, `dav://`, `webdav://`, `google-drive://`..., through the `gio` command or KDE's `kioclient`/kio-fuse, one of them
by `[system] desktop_vfs` through `navigator/lib/system/desktop.py` -- `navigator-gio` and `navigator-kio` skills, which also
have Volumes' Mount/Eject, udisks2's `udisksctl` doing it where neither can, and attaching an `.iso`/`.img` Enter mounts (`loop-setup`), and opening files in desktop applications), inside a zip or tar (Enter on it), in the freedesktop Trash (`trash:///`; F8 moves files there when File
Manager Setup says so, off by default), or in memory (the tests'). F1 Help is a window of Markdown pages from `docs/` (`navigator-help` skill), in English, Latvian, Russian, Hebrew, Arabic, Japanese, Chinese, German, French, Spanish, Portuguese, Italian, Korean, Traditional Chinese, Ukrainian, Polish, Turkish, Dutch, Indonesian, Vietnamese, Thai, Hindi, Bengali, Persian, Urdu, Czech, Swedish, Romanian, Hungarian, Greek, Danish, Finnish, Norwegian Bokmål, Slovak, Bulgarian, Croatian, Serbian, Slovenian, Lithuanian, Estonian, Catalan, Malay, Filipino, Swahili, Azerbaijani, Uzbek, Kazakh, Georgian, Armenian, Belarusian, Galician, Basque, Albanian, Icelandic, Macedonian, Kyrgyz, Turkmen, Tajik, Mongolian, Kurdish, Nepali, Dari and Latgalian (every interface language now has its help); plugins are packages with a `plugin.toml` and a `navigator.plugin.Plugin` subclass, loaded from `plugins/` beside `navigator.ini`, `--plugin-dev DIR` and the `navigator.plugins` entry points (`navigator-plugins` skill; `PLUGINS.md` is the authors' guide, `examples/plugins/protect` the example, `--no-plugins` starts without).

## Environment and commands

- Python 3.12, virtualenv at `venv/` (not tracked): `source venv/bin/activate`
- Seven run-time dependencies, all pure Python: `pyte`, the VT emulator behind `navkit/console.py`, which is what
  makes Ctrl+O possible at all, `pygments`, the lexers behind syntax highlighting (`navigator/lib/highlight/__init__.py`),
  `watchdog`, which tells a panel its directory changed on disk (`navigator/lib/system/dirwatch.py`), `markdown-it-py`,
  which reads Markdown for F3's View > *Markup view* (HTML is the stdlib's `html.parser`; reStructuredText and PDF
  are the `documents` plugin's, with docutils and pypdf, since 2026-12-10), and `python-bidi` (any
  release from 0.4.2: navkit runs its pure-Python `bidi.algorithm`, which 0.5+ keeps beside the Rust one; the
  development venv and the `.deb`/`.rpm` hold 0.4.2, the last without a compiled half) with `arabic-reshaper`, which lay out Hebrew and Arabic (`navkit/bidi.py`), and
  `PyYAML`, which reads YAML for F3's structured view (`navigator/lib/viewer/structured.py`) —
  install them with `./venv/bin/pip install -r requirements.txt`. Everything else is stdlib. Test tooling lives in `requirements-dev.txt`: `./venv/bin/pip install -r requirements-dev.txt`
- FFmpeg's `ffprobe`, when installed, gives Ctrl+L's *Current file* an audio or video file's duration, streams and
  tags (`navigator/lib/system/mediainfo.py`); without it those lines are left out
- squashfs-tools' `unsquashfs`, when installed, reads a `.squashfs`/`.sqfs` image and an AppImage's (Ctrl+PgDn) as an
  archive; deb, rpm, cpio and single `.gz/.bz2/.xz/.zst` files need nothing (`navigator-drives`)
- Three optional extras, each greyed out with what to install when missing: `navigator-fm[sftp]` (paramiko,
  needing the compiled `cryptography`), `navigator-fm[keyring]` (*Save in
  keyring*) and `navigator-fm[images]` (Pillow, compiled: F3 and Ctrl+Q show pictures on a kitty or sixel terminal;
  without it only a PNG on kitty -- `navigator-viewer` skill). `requirements-dev.txt`
  adds paramiko, pyftpdlib, moto and Pillow, so
  `tests/test_sftp.py`, `plugins/ftp/tests` and `plugins/s3/tests` run (else they are skipped). `nav
  sftp://user@host/dir` (or a plugin's `ftp://`, `smb://host/share`, `rclone://REMOTE/`) opens a side there
  (`navigator-drives` skill)
- Plugins from the command line: `./venv/bin/python -m navigator plugin {list,info,search,install,update,remove,enable,disable,new,check}`
  (`navigator/lib/plugins/cli.py`; only those verbs after `plugin`, so `nav plugin` alone still opens a directory of that
  name). Installs go into `$XDG_DATA_HOME/navigator/plugins/` and take effect at the next start; `install ID`,
  `search` and `update` read the plugin index: reviewed entries in `plugin-index/entries/`, built by
  `tools/plugin_index/build_index.py` and published on `gh-pages` under `plugins/` by
  `.github/workflows/plugin-index.yml` (`tools/plugin_index/publish-gh-pages.sh`), signed with the release's key
  (`navigator-plugins`)
- `plugins/*/` are the first-party plugins: `git` (status letters and branch in the panels -- Navigator itself knows no git --, PyCharm's Log, Commit window, Branches) and `documents` (EPUB,
  DOCX, OpenDocument, FB2, `.ipynb`, reStructuredText and PDF in F3's Markup view; docutils, pypdf; rST's and PDF's
  switches and masks on its Options > Settings > Documents page), `binaries` (F3 on ELF/PE/Mach-O: headers, libraries,
  symbols, strings), `httpindex` (web servers' directory listings as a read-only `http(s)://` drive),
  `backups` (restic and borg repositories as read-only `restic://`/`borg://` drives), `tags`
  (Dolphin's `user.xdg.tags` in the panels: mark, column, order, Tag..., Find by tag), `photos` (EXIF columns,
  rename by date taken, transform pictures; Pillow), `k8s` (Kubernetes pods as `k8s://`, `kubectl exec`),
  `assistant` (Claude explains files, writes commands and commit messages; the `anthropic` SDK),
  `s3` (Amazon S3 and compatible endpoints as `s3://`/`s3+http://`; boto3 -- Navigator's own drive until
  2026-12-10, its link manager the generic one read through a `sessions.LinkForm`), `containers` (Docker and
  Podman containers and Android devices over adb as `docker://`/`podman://`/`adb://`, each with a live link manager
  and a Remote shell; Navigator's own until 2026-12-10, on the base's `ExecDrive`), `ftp` (`ftp://`/`ftps://`, ftplib), `smb` (`smb://`, smbprotocol; once the
  `[smb]` extra), `rclone` (`rclone://REMOTE/path`, one `rclone rcd` a connection, *Configure...* through
  `LinkForm.button`) -- the three Navigator's own until 2026-12-10 --, `services` (Utilities > Plugins > Services;
  its root half stays in the base as `navigator/lib/system/rootservices/`, so the root helper runs no plugin code)
  and `processes` (Process list and System monitor) -- both Navigator's own until 2026-12-10, the Options > Settings >
  Tools page gone with them --, `projects` (File > Projects, in its old place; Navigator's own until 2026-12-10: an
  editor window with `keeps_files` gets go-to-definition's file in its own tab, and Startup's *Clear History* fires
  `history.cleared`), `api` (an HTTP API client in Bruno's manner -- `.bru` collections read and written back byte for byte, a request
  window, environments with keyring secrets, auth, history, Postman/OpenAPI/cURL imports; httpx), `lsp` (the editor's language servers over stdio -- `pylsp`, `clangd`, `rust-analyzer`...
  named in `lsp.ini`, which keeps its name and place through `Host.register_config_file`: problems as marks, F12,
  completion, rename, code actions; an editor extension and commands `FileEditor` runs; Navigator's own until
  2026-12-11, its menus in place, its commands' names kept, `[plugin_lsp] enabled` the old `[editor]
  language_servers`), `preview` (the editor's Editor > Options > Split preview, a pane over the editor extension
  API; Navigator's own until 2026-12-11, its menu item and command name kept), `dirsizes` (Disk > Directory
  sizes, ncdu's view; Navigator's own until 2026-12-10, its menu item kept in place), `encryption` (File >
  Encoding > Encryption over gpg/age; Navigator's own until 2026-12-10, through the Manager's public operation
  helpers -- `run_in_box`, `ask_over_targets`, `writes_allowed`, `again_as_root`, `untag_done`, `say_errors`...),
  `mail` (`.eml`/`.mbox` as archives), `snapshots` (previous versions from snapper/Timeshift/ZFS/NetApp),
  `vcs` (hg/svn/jj status letters), `packages` (owning package column, `pkg://` drive),
  `pdftools` (merge, split, extract, rotate, encrypt PDFs), `music` (song tag columns, rename by and edit tags;
  mutagen), `cron` (cron jobs and systemd timers in one window),
  `vaults` (gocryptfs/CryFS/VeraCrypt vaults opened in a panel), `share` (a temporary web share with a QR code;
  segno), `player` (music in the background through mpv's IPC, a queue window), `irc` (an IRC client in mIRC's manner: a
  window per network, a tab per channel and query, SASL/NickServ with keyring passwords, logs read back, DCC; its own
  protocol on asyncio streams, no dependency), and the games off ≡: `fifteen` (the sliding
  puzzle), `snake`, `mines`, `sudoku`, `reversi`, `klondike`; their best scores are `navigator/lib/utilities/scores.py`. In this repository, **not** in Navigator's
  packages (`setup.py` takes `navigator*` only); their wheels are built by the index workflow (`repo:plugins/ID`).
  Tests, one plugin at a time (each has its own `conftest.py`): `./venv/bin/python -m pytest -o addopts="" plugins/ID/tests`;
  after editing its `.nml`, in `plugins/ID`: `PYTHONPATH=.:../.. ../../venv/bin/python -m navml build navigator_plugin_ID`;
  `nav plugin check plugins/ID` (CI loops over all of them). A change is released by raising its version in
  `plugin.toml` and `pyproject.toml`
- Run the file manager: `./venv/bin/python -m navigator [LEFT_DIR] [RIGHT_DIR] [--edit FILE]...` (`--edit`/`-e` opens a file in the editor at the start; Tab switches panels,
  arrows/PgUp/PgDn/Home/End move, Enter descends, typing goes to the command line and Enter runs it there, Ctrl+E/Ctrl+X
  recall commands, Ctrl+R rescans, Ctrl+O shows the console and Shift+PgUp/PgDn (Shift+Up/Down a line; idle, PgUp/PgDn and Home/End) scroll
  it back, F10 opens DOS Navigator's menu, Alt+X quits). `--theme NAME` picks a colour scheme, `--list-themes` names them, `--palette terminal`
  gives the terminal's own scheme back the sixteen colour names, `--colors {auto,mono,8,16,256,truecolor}` overrides the detected colour depth, `--graphics {auto,kitty,sixel,none}` overrides how a picture is drawn (else the terminal is asked once, `navkit-terminal`), `--glyphs {auto,ascii,unicode,nerd}` overrides what the
  terminal's font is assumed to draw, `--charset NAME` the character set of a terminal that is not UTF-8 (else the
  locale's codeset; `navkit-terminal`), `--marks {dos,brackets,boxes}` picks how check boxes and radio buttons look, `--no-dim-modal` stops what is behind a dialog being painted faint,
  `--direction {auto,ltr,rtl}` mirrors the screen (auto: a right-to-left language's catalogue says so)
- Histories and bookmarks (and later positions) live in one SQLite database,
  `$XDG_STATE_HOME/navigator/navigator.db` (else `~/.local/state/navigator/navigator.db`); `--database PATH` uses
  another file for the session. Tables are declared as model documents in `.nml` (`navkit-database` skill)
- An unexpected exception is never silent. System Setup's *Unexpected failures* (`[system] on_error`, or
  `--on-error {dialog,crash}`) either shows a box with the traceback and Continue/Copy/Quit, or quits printing it with
  status 1. Either way it is appended to `errors.log` beside the database, and `faulthandler` writes hard crashes
  there too. A freeze longer than `[system] stall_report` seconds (default 2) is logged as `STALL`, with the input
  before it and every stack; `kill -USR1 <pid>` dumps the stacks there by hand (`navkit-widgets-input` skill, *Failures*)
- Settings live in `$XDG_CONFIG_HOME/navigator/navigator.ini` (else `~/.config/navigator/navigator.ini`), written with
  defaults on first start and rewritten by the Options setup dialogs; `--config PATH` uses another file. A command-line
  flag wins over the file for that session and is never written back
- `extensions.ini`, `viewers.ini`, `editors.ini` and `quickrun.ini` sit beside it too: what Enter, F3/F4 (or
  Alt+F3/Alt+F4) and Ctrl+Shift+F1..F10 run for a file or key, edited from Options (`navigator-user-menu` skill);
  `menu.ini` is F2's user menu (a `.navigator-menu.ini` in a panel's directory or above wins there);
  `highlight.ini` beside them says which Pygments lexer colours which file (`navigator-editor` skill);
  `macros.ini` holds the editor's macros, DN's `MACRO` blocks (`navigator-macros` skill)
- `keybindings.ini` beside it holds every key-table binding, written with the defaults on first start and rewritten by
  Options > Configuration > Key bindings; a line that will not parse warns and keeps its default. That dialog's
  Save/Load write and read whole sets in `keymaps/` beside it; default, WordStar, DN 1.51 and Emacs sets ship in
  `navigator/assets/keymaps/` (`navigator-keybindings` skill). After adding, renaming or rebinding a command,
  regenerate the default set: `./venv/bin/python tools/keymap_default.py`; `--check` exits 1 when it is stale (a test
  runs it)
- Options > Colors keeps the user's palettes beside it, one per theme, as `palettes/<theme>.nss` (what differs from
  that theme, loaded after it and only over it; an old single `palette.nss` is still read for its theme);
  Store palette writes themes into `themes/` there, which `--theme` finds (`colours-themes-glyphs` skill)
- Regenerate `highlight.ini`'s template (`navigator/assets/highlight.ini`) from the installed Pygments after upgrading
  it: `./venv/bin/python tools/highlight_ini.py`; `--check` exits 1 when it is stale (a test runs it)
- Regenerate the character table's data (`navigator/assets/unicode/`: Unicode's `Blocks.txt` for the pinned
  `UNICODE`, the newest any supported Python has, and nerd-fonts' glyph names for `NERD_FONTS`) after raising either
  pin: `./venv/bin/python tools/unicode_tables.py` (downloads both); `--check` exits 1 when they are stale or a
  Python's `unicodedata` is newer than `UNICODE`, offline (a test runs it)
- Regenerate the Chinese calendar's months (`navml/chinese_data.py`, lunar years 1901-2099) from the Hong Kong
  Observatory's conversion tables: `./venv/bin/python tools/chinese_calendar.py [--cache DIR]` (downloads 200
  files); `--check` exits 1 when the module is inconsistent, offline (a test runs it). Saudi Arabia's Umm al-Qura
  months (`navml/ummalqura_data.py`, 1356-1500 AH) the same way from R. H. van Gent's tabulation:
  `./venv/bin/python tools/umm_al_qura.py`, `--check` likewise. The Korean and Vietnamese months
  (`navml/korean_data.py`, `navml/vietnamese_data.py`) are computed by `./venv/bin/python tools/lunisolar.py`, which
  first checks its method against the HKO table and writes nothing if it disagrees; `--check` likewise. Nepal's
  Bikram Sambat (`navml/nepali_data.py`) by `./venv/bin/python tools/bikram_sambat.py`: the years three packages'
  tables agree on (fetched from PyPI as data), then computed by the rule it verifies against them; `--check`
  likewise. The Badíʿ calendar's Naw-Rúz days (`navml/badi_data.py`) by `./venv/bin/python tools/badi.py`: the
  World Centre's 172-221 BE as transcribed in it, the later ones by the equinox and sunset at Ṭihrán, checked
  against those; `--check` likewise. Turkey's Diyanet and the MABIMS Hijri calendars (`navml/diyanet_data.py`,
  `navml/mabims_id_data.py`, `navml/mabims_my_data.py`) by `./venv/bin/python tools/hijri_criteria.py [--only NAME]`
  (slow: a whole-Earth crescent scan a month): van Gent's published months, then computed by each crescent rule,
  verified against those first, with `tools/moon.py`'s Moon (`python tools/moon.py` self-tests it); `--check`
  likewise
- Regenerate the colour schemes from a DOS Navigator distribution:
  `./venv/bin/python tools/palconv.py path/to/DN/COLORS --out navigator/styles/themes`; `--dump ONE.PAL` prints one
  palette's decoded slots instead. The fourteen modern themes (ember, paper, nord, solarized-light, gruvbox, gruvbox-light,
  tokyo-night, everforest-light, catppuccin-latte, one-dark, one-light, kanagawa, phosphor, sepia) have no `.PAL`: they are
  written from role palettes by `./venv/bin/python tools/themegen.py`; `--check` exits 1 when one is stale (a test runs it)
- Captions are translated: English is the key, catalogues are `navml/locales/*.toml` and `navigator/locales/*.toml`
  (plus `locales/` beside `navigator.ini`). `--language CODE` or Options > Interface picks one, else `$LANG`.
  `./venv/bin/python -m navml extract CODE navml navigator` adds what is missing to each package's
  `locales/CODE.toml` (any package directory or dotted name; navml alone by default), `tools/i18n.py extract CODE` does
  both layers, `tools/i18n.py check` exits 1 on gaps and hotkey clashes, English included (a test runs it; `i18n` skill).
  `./venv/bin/python tools/fitcheck.py [--language CODE]... [--check]` opens every dialog and window in each language
  (the screenshot scenes' boxes, then every other class made bare) and names each caption wider than its control;
  `--check` exits 1 on any. Run it after adding or changing a translation or a box's layout (tests run the bare half
  and Settings; the scenes take minutes)
- See what a terminal sends while it is in Navigator's modes (raw, mouse, bracketed paste, kitty flags):
  `./venv/bin/python tools/keyprobe.py [--legacy] [--no-mouse]`, `q` twice or Ctrl+C quits -- the way to find out whether a key
  the terminal binds for itself (Ctrl+Shift+V) arrives as a paste or as a key
- Build the website (Help's pages, and the `plugins/` plugins' manuals under `CODE/plugin_ID/`, as static HTML in
  Navigator's look, `navigator-website` skill):
  `./venv/bin/python tools/website/build.py [--base-url https://navigatorfm.org/]` into `build/site/`; `--check`
  exits 1 on a broken link or anchor (a test builds two languages). The release workflow publishes it on gh-pages,
  and so does `.github/workflows/site.yml` (by hand, or on a push changing `docs/`, `devdocs/` or `tools/website/`)
- Regenerate the man page (`packaging/share/man/nav.1`, committed, from `nav`'s and `nav plugin`'s argument parsers:
  `navigator.__main__.argument_parser`, `navigator.lib.plugins.cli.parser`) after adding or changing an option:
  `./venv/bin/python tools/manpage.py`; `--check` exits 1 when it is stale (a test runs it; `release-packaging`)
- Regenerate the library reference (`devdocs/reference/`, one Markdown page a module, from docstrings, `#:`
  comments and `.nml` declarations; committed) after changing any of them: `./venv/bin/python tools/apidoc.py`;
  `--check` exits 1 when a page is stale or a public name has no description (a test runs it), `--missing
  [PREFIX]` lists those. The programming guides beside it, `devdocs/guides/en/`, are hand-written; their code
  blocks are compiled, parsed and (marked `<!-- test -->`) run by `tests/test_devdocs.py`. They are translated into
  `devdocs/guides/CODE/` (prose only: `./venv/bin/python tools/guides.py status|sync|stamp|anchors`; after editing
  an English guide run `sync`); the reference stays English. Neither is in the wheel; both are built into the site
  under `dev/` (`developer-docs` skill)
- Regenerate the screenshots: `./venv/bin/python tools/screenshot.py` paints each scene headless (pinned
  directory, clock and console). The README's writes `docs/screenshot.svg` plus the text copy between the README's
  `<!-- screenshot:begin/end -->` markers; Help's are cropped and written twice, `docs/en/shots/NAME.svg` and `.ans`
  (`navigator-help` skill). `--check` exits 1 when any is stale (a test runs it with `--no-readme`, the README's
  going stale with the version), `--only NAME` paints one, `--theme`/`--size`/`--language` pick how. A plugin's
  scenes are `plugins/ID/screenshots.py`'s `scenes(tool)`, painted with that plugin loaded into its own
  `navigator_plugin_ID/docs/CODE/shots/` (`--language` only where its Help has that language)
  The README links the SVG by absolute `raw.githubusercontent.com` URL because PyPI renders the same README
- Regenerate the widget showroom's pictures (`devdocs/guides/en/widgets/shots/`, one a page, painted from each page's
  `<!-- shot: WxH -->` Python block in the default theme; a page needing a menu open or a list dropped has
  `tools/widget_stages/NAME.py`): `./venv/bin/python tools/widget_shots.py [--only NAME]`; `--check` exits 1 when one
  is stale (a test runs it; `developer-docs` skill)
- Regenerate a component's Python from its markup: **`./venv/bin/python -m navml build navkit navml navigator`** — both
  component packages, and navkit for `Application`'s `_surface.pyi` (below), and naming them is necessary because the no-argument form builds the installed `navml` package
  alone, which is the edit-in-site-packages workflow rather than this repository's. `--check` reports markup that no
  longer matches its generated half and exits 1, which is what to run after editing any `.nml`; a generated file is
  only ever overwritten if its first line is `# navml: generated`
- Run the tests: `./venv/bin/python -m pytest`; one file with `... -m pytest tests/test_screen.py`; one test with
  `... -m pytest tests/test_screen.py::test_only_changed_cells_are_emitted` or `-k <substring>`
- pytest config lives in `pyproject.toml`; `pythonpath = ["."]` is what lets tests import `navkit` and `navigator` from
  the repo root

## Testing

`tests/conftest.py` carries the three things every application test needs (`FakeTerminal`, `run_app`, `settle`,
with `Until`, `IDLE`, `LISTED` and the async waits, live in `navigator/testing.py`, which plugin authors use too, and
which conftest re-exports):

- `FakeTerminal` — stands in for the tty (`is_tty` false, so no reader or raw mode is installed) and records one
  `frames` entry per flush. `len(frames)` is therefore the number of repaints that produced actual output, while a
  widget's own render counter is the number of render passes; an unchanged frame renders but writes nothing, so assert
  on whichever of the two you actually mean.
- `run_app(app, actions)` — runs the app to completion on `asyncio.run`, applying each action (an event to post, or a
  callable taking the app) once the loop is live, and exiting afterwards if the app has not already stopped. Everything
  is wrapped in a timeout so a stuck loop fails instead of hanging the suite.
- `settle()` — runs the queued reactive effects, which is what the event loop does between dispatching a batch and
  painting. A test that drives a widget's model directly (`panel.enter()`, `panel.reload()`, `panel.cursor = 99`) has no
  loop draining the scheduler, so it must call this between acting and asserting. Tests going through `run_app` never
  need it. An autouse fixture clears the shared scheduler around every test so one test's queued work cannot leak into
  the next.

Tests drive the loop through `Application.post_event()` and read `Application.is_running` and `Application.busy`
(events queued or a batch being handled); they exist so tests never have to reach into the private queue. `run_app`
waits out `busy` after every action, so the next step sees what the last one posted -- but not work an event only
started (a file F4 reads on a thread): wait for that with an `Until` on its result, never a bare `lambda a: None`. Actions posted in a single callback land in one batch, which is how the "one frame
per batch" behaviour is asserted. **`NAVIGATOR_SLOW_THREADS=0.05 ./venv/bin/python -m pytest`** delays by that long
everything submitted to a `ThreadPoolExecutor` (`Background`, `asyncio.to_thread`, `run_in_executor`) and every thread
whose target is navkit's, navml's or Navigator's (`tests/conftest.py`), so a test counting on a fixed number of steps
fails every time rather than once in a hundred runs under load: run it after writing tests that open, read, save or
list anything. The panel's directory scans are delayed only with `NAVIGATOR_SLOW_SCANS=1` as well (a listing waits
`SCAN_GRACE` on the loop, which the delay pushes past): a test reading a panel it just moved, re-sorted or filled
with a search waits with `LISTED` (no panel has a read in flight), after `IDLE` when a task asks for the read.

For the parts a fake terminal cannot cover — raw mode, real escape output, `SIGWINCH` — run `python -m navigator` on a
pty (`pty.fork`, set the window size with `TIOCSWINSZ`, write key bytes to the master fd, read back what it paints).
`tests/test_pty_end_to_end.py` does this for `--language he` (mirrored screen, `CSI 8 l`/`8 h`, quitting) and is
skipped unless asked for: `NAVIGATOR_PTY_TESTS=1 ./venv/bin/python -m pytest tests/test_pty_end_to_end.py`.

## Rules every change risks breaking

Each was found by running something, not by reasoning; the owning skill has the detail.

- **Every `on_*` handler is `async def`**; navkit refuses a synchronous one. A hook that cannot be awaited where it is
  called (`mounted()`, `unmounting()`) gets no `on_*` name.
- **A handler starts a dialog; it does not wait for one** -- `self.spawn(self._work())`, never `await dialog.execute()`
  inside a handler, which deadlocks the frame loop.
- **Effects belong in `mounted()`, not `__init__`**, for any widget that can be removed and put back; `remove()` disposes
  a subtree's effects.
- **A dialog's geometry must be bound, not assigned**, or `overlay()` makes it full-screen.
- **A property a widget navigates cannot be bound** (`Panel.path`): give it a starting value with `name = expr` in
  markup, or seed it after `super().__init__()` when only a constructor argument knows it.
- **Assigning a value over a live binding raises**; `unbind()` first. **A collection must be replaced** to count as
  changed. **A computed may not write.** A widget's `style` is computed -- author `inline_style`/`merge_style()`.
- **The application's own `on_key`/`on_mouse_click` step aside while `app.modal` is set.**
- **Focus moves in the same call that changes what is shown, never from an effect** (an effect runs after the batch).
- **Nothing that can wait on a disk runs on the loop.** Read or write on a thread through
  `navigator.lib.system.progress.run_with_progress` (with a box) or `navml.background.Background` (a widget's small read); the
  thread shares plain fields and a stop flag, never anything reactive. Single syscalls on a path just named stay
  (`navigator-file-ops` lists them).
- **An operation that changes files goes through the `file.*` hooks** (`navigator/lib/plugins/hooks.py`): copy,
  move, erase, mkdir, rename, link, attributes, the editor's and viewer's writes, UU, split/combine, encryption, text
  conversion and checksum files already do, Undo's runs with `undo=True`. A new one asks `before` (a plugin may refuse) and tells `after` -- from a
  worker thread through `hooks.asker(job, origin)` -- or a guard plugin is bypassed (`navigator-plugins`).
- **Models are touched through their class** (`HistoryEntry.where(...)`), and the database is opened only in `main()`;
  tests get a fresh `:memory:` one each.
- **After editing any `.nml`**, run `./venv/bin/python -m navml build navkit navml navigator` and check with `--check`.
  The same after changing a method or an import in a component's hand-written `.py` half or one of its mixins: the
  generated `.pyi` copies both, and `tests/test_nml_build.py` fails when it is stale. A Python-only class split into
  mixins (`FileEditor`, `FileViewer`, `Application`) gets a generated `<stem>_surface.pyi` the same way, which its
  mixins are typed against.
- **A class too big for one file is split into `navkit.widget.Mixin`s**, one module per feature beside it
  (`Manager`, `Panel`, `Shell`, `FileEditor`, `FileViewer`; navkit's `Application` in `navkit/app/`): methods only;
  state, `keys` and `checks` stay in the class
  (`navml-components`, *A big hand-written half: mixins*).
- **A sheet cannot be parsed before the widgets it styles are imported** (`load_scheme()` imports `Panel` first).
- **User-visible text goes through `tr()`/`tr_n()`** with a literal English key and whole-sentence placeholders;
  markup captions are wrapped by the generator (`i18n` skill).
- **Text is painted with `draw_text`/`draw_runs`, never cell by cell**, and a caption with a highlighted letter in one
  `draw_runs` call: otherwise Hebrew and Arabic come out reversed and a mirrored screen reverses it (`navkit-bidi`).
- **Assets go through `importlib.resources`**, and a new asset directory needs a `[tool.setuptools.package-data]` entry.

## Working conventions

- Keep `navkit` free of any dependency on `navml` or the application; keep `navml` free of any dependency on the file
  manager. The dependency direction is strictly one-way.
- Prefer recreating original DOS Navigator behaviour over inventing modern alternatives when the two conflict --
  fidelity is the point of the project. A departure is recorded where it is made, with its reason. The **two standing
  exceptions** are the Nerd Font icon gutter in `Panel` and the mirrored screen of a right-to-left language
  (`navkit-bidi`), both asked for; don't re-litigate them, and don't read them as licence for the next modern
  flourish. The `dn-porting` skill has the method.
- **Where notes go**: a feature's rules go in its skill's `SKILL.md`; longer rationale goes in that skill's
  `reference/`, with its heading added to the index in `navml/DESIGN.md` or `navkit/DESIGN.md`. A new subsystem gets a
  new skill. Keep this file to what every task needs.
- There is no lint tooling configured yet. When adding one, record the command here. One lint check is a test:
  `tests/test_undefined_names.py` fails on a global a module's code reads but never binds (pyflakes' *undefined
  name*, by `symtable`), the `NameError` a key would otherwise find. pyright (in `requirements-dev.txt`, configured in
  `pyproject.toml`'s `[tool.pyright]`) type-checks on demand: `./venv/bin/pyright`, or `./venv/bin/pyright FILES`. The
  code is not clean under it (some 3500 errors, a fifth in the generated halves), so compare a change's error count
  with the one before it rather than expecting zero.

## Skills

| Skill | Covers |
|---|---|
| `navml-markup` | writing `.nml`: imports, ids, properties, aliases, events, expressions, `style:`/`keys:`, handlers |
| `navml-components` | two halves, component directories and groups, the merge/finder, parser and generator internals |
| `navml-library` | dialogs and controls, layouts, history, the four dialog rules, About |
| `navml-windows-menus` | desktop, windows, modal stacking, window list/tile/cascade, menus and their API, the command palette (Alt+Shift+P) |
| `navkit-database` | the SQLite database, `Model`/`Query`, model documents in `.nml`, schema fingerprints and migration, `--database` |
| `navkit-reactive` | `reactive`/`computed`/`effect`/`bind`, type checks, binding rules |
| `navkit-stylesheet` | `.nss` language, cascade, parts, `StyleProperty` |
| `navkit-widgets-input` | loop and frame order, render tree, focus, emit, lifecycle, modal, cursor, mouse, timers, commands and key tables, key bar |
| `navkit-terminal` | tty, input parser, kitty protocol, key decoding, capabilities, OSC 8, clipboard, keyprobe |
| `colours-themes-glyphs` | palconv and themes, palette pinning, glyph tiers, icons, file-type colours |
| `console-command-line` | console/pyte/pty, subshell, Ctrl+O, the command line, completion, history, atuin |
| `navigator-panels` | Manager and Panel: view modes, tagging, quick search, hidden files, hiding sides |
| `navigator-trees` | TreeView, DirectoryTree, Alt+T, the tree window, Disk > Volumes (Directory sizes is the `dirsizes` plugin) |
| `navigator-desktop` | Options > Save/Load desktop, `desktop_state`, Startup's *Autosave desktop* |
| `navigator-user-menu` | F2's `menu.ini` user menu, its macros, running an item, `tempdir`/`system.temp_dir`; the `.ini` associations (Enter, F3/F4, Quick run) |
| `navigator-processes` | The `processes` plugin's Utilities > Plugins > Process list (FAR's process panel, a departure): `/proc` model, CPU sampling, tree, signals and the base root helper's `kill`, `[plugin_processes] refresh`; the base keeps `ColumnList`/`ProcessFilter` (`navigator/widgets/shell/process_list/`) |
| `navigator-services` | The `services` plugin's Utilities > Plugins > Services (a departure): the service-manager `Backend` interface with systemd, OpenRC, runit and SysVinit, start/stop/enable as root through the base's own root copy `navigator/lib/system/rootservices/` (no plugin code runs as root), F3's journal, F4's unit file, `[plugin_services]` |
| `navigator-monitor` | The `processes` plugin's Utilities > Plugins > System monitor (a departure): per-processor load and clocks, memory/commit/swap, hwmon temperatures and fans, the window that sizes itself to them, `[plugin_processes] monitor_refresh` |
| `navigator-calculator` | Ctrl+F6's calculator: DN's Classic and the Simple/Scientific/Programming faces, the parser's `Context`, the pads, `[calculator]` |
| `navigator-macros` | Key macros (Ctrl+J R N records anywhere, Ctrl+J N plays; `KeyMacro`, `>MACRO<`) and the editor's `macros.ini` (Ctrl+J 0) |
| `navigator-game` | ≡ > Game (Alt+F9): DN's Tetris and Pentix, the Top Ten, *Setup game* |
| `navigator-bookmarks` | Alt+F1/Alt+F2/Alt+C bookmarks, first set and seeding, `PopupMenu` |
| `navigator-gio` | the `gio` command: Volumes' Mount/Unmount/Eject, Enter/Open with in desktop applications, GVfs drives, `gio trash`; the `desktop.py` facade and `[system] desktop_vfs` |
| `navigator-kio` | KDE's KIO/Solid commands (`kioclient`, `solid-hardware6`, `ktraderclient6`, `kstart`, kio-fuse over `dbus-send`): the same four features as `navigator-gio` |
| `navigator-drives` | `Location`/`Drive`, SFTP, archives and the in-memory drive, sessions, credentials, `UseFile`, SSH link, Disconnect, the *Link* box, what still needs the disk |
| `navigator-viewer` | F3 viewer and Ctrl+Q quick view |
| `navigator-website` | `tools/website/build.py`: Help's pages as a static site in Navigator's look, `palette.css` from `default.nss`, relative links, the site's own pages, publishing on gh-pages |
| `navigator-help` | F1 Help: `HelpWindow`/`HelpViewer`, Markdown pages under `docs/en/` (one directory a language), the Markdown subset, links and topic ids, screenshots as `.svg` + `.ans`, the `$help-*` colours |
| `navigator-editor` | F4 editor |
| `navigator-projects` | The `projects` plugin's File > Projects (in its old place; a departure): `ProjectWindow` (tree, divider, tabs over one swapped `FileEditor`), navml's `TabStrip`, `ProjectTree`, the `Project` record |
| `navigator-keybindings` | `keybindings.ini`, navkit's run-time key-table overrides, the Key bindings and *Press a key* dialogs |
| `navigator-settings` | `navigator.ini`, `SETTINGS`, precedence, the Options setup dialogs |
| `navigator-file-ops` | copy, move, symlink, erase, attributes, mkdir, jobs |
| `navigator-compare` | Compare directories (tagging, the recursive Synchronize window), File > Compare files side by side |
| `navigator-elevation` | *As root*: sudo/pkexec, the root helper and `RootDrive`, wiring an operation to offer it |
| `i18n` | `tr`/`tr_n`, TOML catalogues, generated live captions and yielding bindings, `--language`, `tools/i18n.py` |
| `navkit-bidi` | Hebrew/Arabic layout (`navkit/bidi.py`), `draw_runs`, the mirrored screen, `Widget.mirrors`, `--direction`, kitty/VTE handling |
| `navigator-plugins` | the plugin loader (`navigator.plugins` entry points, `plugins/` beside `navigator.ini`, `register`/`start`/`stop`, `--no-plugins`, `[plugins]` in navigator.ini) navkit's hook bus (`HOOKS`, declared names, `before` veto/`after`/`fire`, where each is fired) and what a plugin registers (`Host.register_*`: commands, keys, settings sections, key tables, window kinds, stylesheets, help, connection schemes, archive readers, F3 viewers and Markup formats, `.ini` layers, panel columns and decorations, context-menu entries, bookmark places, F2 items, Settings pages) |
| `developer-docs` | `devdocs/`: the library reference `tools/apidoc.py` generates (what counts as public, inherited docs, anchors), docstring conventions, the programming guides and their test, the site's `dev/` section |
| `release-packaging` | PyPI, version, `.deb`/`.rpm` and `nav.pyz` (one staged tree, `packaging/stage.sh`), the AUR PKGBUILD, COPR's specs, the Gentoo overlay, the OBS spec, nixpkgs' package.nix, desktop files and man page, repositories, GPG, release workflow |
| `dn-porting` | finding DN's source, naming after it, recording departures |

P.S. NEVER suggest to commit code, unless you are explicitly asked to do so.
