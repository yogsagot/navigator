# Plugins

A plugin is code that someone other than Navigator's authors wrote, which Navigator loads when it starts. A plugin can
add commands, menu items, windows, settings, panel columns, connections and archive formats, or refuse an operation (a
plugin can keep certain files from being erased, for instance). Plugins are not part of DOS Navigator, which had none.

**A plugin runs with your rights**: it can read and change whatever you can. Install plugins from the catalogue, whose
plugins someone has read, or from people you trust.

Every change to the plugins takes effect when Navigator next starts. Navigator never loads or unloads a plugin while it
runs.

## The Plugins box

`Options > Plugins` lists every plugin, with its version and its state:

| State | What it means |
|---|---|
| Running | Loaded and working |
| Off | Disabled; Navigator does not load it |
| Failed | It raised an error while loading or starting, and was left out. The line under the list says why, and `errors.log` beside Navigator's database has the details |
| Not for this Navigator | It was written for another version of Navigator, or of its plugin interface, and is not loaded |
| On after a restart, Off after a restart, Removed after a restart, *version* after a restart | A change that waits for Navigator to start again |

The line under the list describes the plugin under the cursor and says where it comes from: installed by Navigator,
installed with pip, or a directory in `plugins/` beside `navigator.ini`.

| Button | What it does |
|---|---|
| Enable, Disable | Turns the plugin on or off from the next start. It is written in `navigator.ini`, under `[plugins]` |
| Remove | Removes a plugin Navigator installed, and asks whether to remove its settings, its tables in the database and its files too. A plugin installed with pip is removed with pip; one in `plugins/` by deleting its directory |
| Install | Installs a plugin from a file or an address (see below) |
| Catalogue | Opens [the catalogue](#the-catalogue) |
| Settings | Opens the plugin's page of `Options > Settings`, for a running plugin that has one |
| Restart now | Starts Navigator again, keeping the windows on the desktop, so the changes take effect. It asks about unsaved texts and work in the background as quitting does |
| Close | Closes the box. What the buttons did is kept |

## The catalogue

`Catalogue` reads the plugin index, the list of plugins that Navigator's maintainers have read, and shows them. Type in
`Find` to keep the plugins with every word typed in their name or description. The list shows each plugin's newest
release that suits this Navigator, Python and computer, and which version is installed, if any. `Install` installs that
release.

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
nav plugin search WORDS            the catalogue's plugins with those words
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
