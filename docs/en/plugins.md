# Plugins

A plugin is code that someone other than Navigator's authors wrote, which Navigator loads when it starts. A plugin can
add commands, menu items, windows, settings, panel columns, connections and archive formats, or refuse an operation (a
plugin can keep certain files from being erased, for instance). Plugins are not part of DOS Navigator, which had none.

**A plugin runs with your rights**: it can read and change whatever you can. Install plugins from the catalogue, whose
plugins someone has read, or from people you trust.

Every change to the plugins takes effect when Navigator next starts. Navigator never loads or unloads a plugin while it
runs.

## Where plugins add to the menus

Plugins do not lengthen Navigator's menus. A game is in `≡ > Games`, which takes the place of *Game* once a game
plugin is installed, with Navigator's own game first. What a plugin adds to another menu is in that menu's *Plugins*
submenu (`Utilities > Plugins`, `Disk > Plugins`), as what it adds to a right-click menu is in that menu's *Plugins*
submenu. Each appears only when some plugin has put something in it.

A feature that was part of Navigator before it became one of [Navigator's own plugins](#navigators-own-plugins)
keeps its old place: *File > Projects*, *File > Encoding > Encryption*, *Editor > Options > Split preview*, *Editor > Language server*, *Disk > Directory sizes*, and the entries of
*Utilities > Link* and *Utilities > Remote shell*.

## Navigator's own plugins

Navigator's authors write these plugins too, but they are not part of Navigator's packages: install one from [the
catalogue](#the-catalogue) or with `nav plugin install ID`. Once installed, its manual is listed under *Plugins* at
the end of Help's contents.

| Plugin | What it adds |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP and FTPS servers, Windows and Samba shares, Amazon S3 and compatible storage, and every remote rclone has |
| `containers`, `k8s` | Docker and Podman containers, Android devices over adb, Kubernetes pods |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument and others shown as a page by `F3` |
| `encryption` | *File > Encoding > Encryption*, with GnuPG or age |
| `dirsizes` | *Disk > Directory sizes*: what takes the room under a directory |
| `preview` | *Editor > Options > Split preview*: Markdown and HTML rendered beside the editor's text as you type |
| `lsp` | *Editor > Language server*: problems, definitions, completion and rename from language servers |
| `api` | *Utilities > Plugins > API client*: HTTP requests sent and kept as Bruno keeps them, with environments and history; Postman, OpenAPI and cURL imported |
| `irc` | *Utilities > Plugins > IRC client*: IRC as mIRC talks it, a tab for each channel and query, with logs and DCC file transfers |
| `projects` | *File > Projects*: a folder's tree beside the editor, its files in tabs |
| `processes`, `services` | The process list and the system monitor; the system's services |
| `git`, `vcs` | git's log, commits and branches; status letters for git, Mercurial, Subversion and Jujutsu |

The catalogue lists the rest: backups, snapshots, vaults, tags, photos, music, PDF tools, a music player, cron jobs, a
web share, an assistant and games.

## The Plugins box

`Options > Plugins` lists every plugin, with its version and its state:

| State | What it means |
|---|---|
| Running | Loaded and working |
| Off | Disabled; Navigator does not load it |
| Failed | It raised an error while loading or starting, and was left out. The lines under the list say why, first; [`Why`](#when-a-plugin-fails) shows the whole report |
| Not for this Navigator | It was written for another version of Navigator, or of its plugin interface, and is not loaded |
| On after a restart, Off after a restart, Removed after a restart, *version* after a restart | A change that waits for Navigator to start again |

The lines under the list are about the plugin under the cursor: why it failed or is left out, if it did, then its
description, its category and tags, then where it comes from: installed by Navigator, installed with pip, or a directory in `plugins/` beside
`navigator.ini`.

| Button | What it does |
|---|---|
| Enable, Disable | Turns the plugin on or off from the next start. It is written in `navigator.ini`, under `[plugins]` |
| Remove | Removes a plugin Navigator installed, and asks whether to remove its settings, its tables in the database and its files too. A plugin installed with pip is removed with pip; one in `plugins/` by deleting its directory |
| Install | Installs a plugin from a file or an address (see below) |
| Catalogue | Opens [the catalogue](#the-catalogue) |
| Settings | Opens the plugin's page of `Options > Settings`, for a running plugin that has one |
| Why | For a plugin that failed or is left out: [why](#when-a-plugin-fails), in full |
| Restart now | Starts Navigator again, keeping the windows on the desktop, so the changes take effect. It asks about unsaved texts and work in the background as quitting does |
| Close | Closes the box. What the buttons did is kept |

## When a plugin fails

`Why` opens a box with the reason the plugin failed and, under it, the report Navigator wrote in `errors.log` (beside
its database) when the plugin raised an error while it was imported, registered or started: the error and the lines of
code it came from, the last line the error itself. `Copy` puts the reason and the report on the clipboard, to send to
whoever maintains the plugin. A plugin left out before any of its code ran (its `plugin.toml` could not be read, or it
is for another Navigator) has no report: the reason is all there is.

Common reasons:

| Reason | What to do |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | The plugin needs a library that is not installed. Reinstall it from the catalogue, which installs what it needs, or install the library |
| `... is not an installed package` | An entry point names a package Python cannot find: a plugin removed with pip but not completely. Reinstall or remove it with pip |
| `... has the id` | Two plugins have the same id; the first found is loaded and the other left out |

## The catalogue

`Catalogue` reads the plugin index, the list of plugins that Navigator's maintainers have read, and shows them in a
grid as large as the screen allows. Type in `Find` (or just type in the grid) to keep the plugins with every word typed
in their name, description or tags. `Category` keeps those of one kind: files and drives, viewers and documents,
development, system, multimedia, productivity, AI, games, or all of them. Each row shows:

| Column | What it shows |
|---|---|
| Status | *Installed*, *Update* (a newer release than yours is out), *Unavailable* (no release suits this Navigator, Python or computer), or nothing: not installed |
| Plugin, Name | The plugin's id and its name |
| Category | What kind of plugin it is (on a screen wide enough; otherwise it is shown under the grid) |
| Latest | Its newest release that suits this Navigator, Python and computer |
| Installed | The version you have, if any |
| Description | What it does (on a screen wide enough; otherwise it is shown under the grid) |

Installed plugins are drawn in the list's highlight colour, updates in bold, and unavailable ones faint. Click a
column's title to sort by it, and again to reverse. The line over the grid counts the plugins listed, how many are
installed and how many have an update. Under the grid is the description of the plugin at the cursor, its category and
tags, and what is installed of it.

The button beside it says what it will do: `Install` installs the newest suitable release, `Update` replaces your
version with it, and it reads `Installed` (and does nothing) when you have the latest. Double-clicking a row, or Enter
on it, does the same. The catalogue stays open, its
row turning *Installed*, so you can go on to the next plugin. `Update all`, at the top, updates every plugin that has
an update, one after another under a progress bar; `Cancel` stops once the plugin being installed is done, and a
plugin that fails is said at the end while the rest still update. What is installed runs from Navigator's next start:
closing the catalogue goes back to the Plugins box, where `Restart now` does it.

Each plugin and every library it needs is downloaded and checked against the checksum the index gives; a file that
differs is refused. The index is signed, and Navigator checks the signature when `gpg` is installed. When the line at the
bottom of the catalogue says that the index is not verified, Navigator could not check it, and relies on the secure
connection and the checksums.

## Installing from a file

`Install` asks for a plugin's wheel (a `.whl` file), a `.zip` of its package, or an `https://` address of either. No one
has reviewed a plugin installed this way, so Navigator asks before installing it.

## From the command line

The `nav plugin` command does the same without opening Navigator:

```
nav plugin list                    every plugin and its state
nav plugin search WORDS            the catalogue's plugins with those words (--category ID: of one kind)
nav plugin install NAME            a plugin from the catalogue (NAME==VERSION for one release)
nav plugin install FILE.whl        a plugin from a file or an https:// address, after asking
nav plugin update                  newer releases of what the catalogue installed
nav plugin disable NAME            and enable
nav plugin remove NAME             --purge removes its settings, tables and files too
nav plugin info NAME               what the plugin says of itself, and where it is
```

`nav --no-plugins` starts Navigator without any plugin, which helps when a plugin stops Navigator from working.

## Where plugins are kept

Navigator keeps the plugins it installs in `~/.local/share/navigator/plugins/` (under `$XDG_DATA_HOME` when that is set),
and a plugin's own files in `~/.local/share/navigator/plugin-data/`. Navigator loads no plugin from a directory that
another user can change. A plugin's help pages are listed on the contents page of this help, under *Plugins*.
