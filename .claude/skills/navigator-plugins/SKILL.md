---
name: navigator-plugins
description: Plugins and hooks -- navkit/hooks.py (HOOKS, declare, Hooks.on/before/after/fire, Call, Veto, Subscription, owners, phases), navml/hooks.py and navigator/lib/plugins/hooks.py (every hook declared and its payload), navigator/lib/plugins/__init__.py (Plugins.discover/register/start/stop, Record, Host, the navigator.plugins entry-point group, plugins/ beside navigator.ini, --plugin-dev), navigator/plugin.py (the Plugin base class, API_VERSION) and navigator/lib/plugins/manifest.py (plugin.toml, version ranges), the `[plugins]` section (`enabled`, `disabled`, read by `configured()` from `SETTINGS.extras`) and --no-plugins, main()'s load_plugins and Navigator.on_start/on_stop, where each hook is fired (copy/move/erase/mkdir/rename pipelines, Panel._apply, Desktop, Settings.save, SESSIONS), and the Host.register_* registries: navkit.commands extend/add_keys, settings.register_section, keybindings.register_table, desktop_state.register_kind, scheme.register_sheet, pages.register_root, menu items. Use when adding a hook point, a Host method, a registry, or anything a plugin needs from Navigator.
---

# Plugins and hooks

Not DN's: DOS Navigator had none. **Steps 1-5 of the plugin work are here**: the loader, the hook bus, the first
registries (commands, keys, settings sections, key tables, desktop-state kinds, stylesheets, help roots, menu items), the
domain ones (connection schemes, archive readers, F3 viewers and Markup formats, layered `.ini` data, panel columns and
decorations) and the popups (every context menu, the bookmarks box, F2's user menu) with Settings pages. What is still
closed is listed below.

**The authors' guide is `PLUGINS.md`** at the top of the repository (linked from the README's *Plugins*, by absolute
URL since PyPI shows the README): keep it in step with any `Host` method or hook added here. **The example is
`examples/plugins/protect`**, loaded through the real loader by `tests/test_example_plugin.py`; it uses vetoes, an
after hook, a section, a command with a menu item and a key, a context-menu entry carrying a field, and a column.
There is **no F1 Help page** for plugins, by decision: F1 Help is the user's manual, and writing plugins belongs in the
software developer's manual, which does not exist yet. Until it does, `PLUGINS.md` is where plugin documentation goes.

## The contract with a plugin author

A plugin is **a package with a `plugin.toml`** (`navigator/lib/plugins/manifest.py`: `id`, `name`, `version`, `api`,
`entry`, optional `navigator` range, `[data]`) whose `entry` names a subclass of **`navigator.plugin.Plugin`**
(`register()` before any screen, `async start(app)` with the desktop up, `async stop(app)` on the way out after the
desktop is saved; each may be a plain `def`; `sections`/`models` class tuples; `self.host`, `self.settings`,
`self.data_dir`, `self.cache_dir`, `self.log`). **A plugin with `.nml` ships its generated `*_nml.py` and `.pyi`**
(`python -m navml build`); Navigator never compiles markup at load time. The first module-functions contract of the
preparation steps is gone (no outside plugin existed); a `name.py` or a package without a manifest in `plugins/` is
reported and left out. Tests write plugins the short way through `tests/plugin_kit.py`'s `write_plugin`, whose shim
class calls module-level `register(host)`/`start(app)`/`stop(app)`; `tests/test_plugin_loader.py` and the example are
the class as an author writes it.

**Discovery reads manifests only** (`Plugins.discover`): `plugins/` beside `navigator.ini` (each subdirectory with a
`plugin.toml` is the package; its `package` must be the directory's name), then `--plugin-dev` directories, then the
entry points (`_point_manifest`: `find_spec` of the **top-level** name the value names, which runs nothing, and
`plugin.toml` at its root; the entry point's name must be the manifest's id). The first of an id wins. `disabled`
(`[plugins] disabled`) and `incompatible` (`manifest.compatible`: `api` not in `SUPPORTED_APIS`, or this version
outside `navigator` -- an in-house `>=,<=,>,<,==,!=,==X.*` subset on release numbers, there being no `packaging` under
the `.deb`) are listed and **never imported**. A directory plugin's parent goes at the **end** of `sys.path` (so it
never hides a module Navigator imports); `_fresh` drops a cached package of the same name from elsewhere (tests reuse
names). Register: import `entry`, check `issubclass(Plugin)`, make it with `(manifest, host)`, then `_assets` --
`register_package`, `docs/` → `register_help`, `styles/*.nss` → `register_stylesheet(own(stem))`, `layers/*.ini` →
`add_config_layer`, `sections`, `models` (`Host.register_models`: tables `plugin_<id>_*` only) -- then `register()`.
Install, remove, enable and disable **take effect at the next start**: nothing is ever unloaded (a decision: Python
cannot reliably drop a module widgets still reference). The `_plugin_registries` fixture now snapshots `sys.path` and
drops the modules imported from directories a test added.

## The store and `nav plugin` (phase 2)

`navigator/lib/plugins/store.py` (layout in its docstring: `<id>/active`, `<id>/<version>/lib/` and `INSTALLED.json`,
`pending.json`), `wheel.py` (stdlib-only wheel reader and unpacker) and `cli.py` (`nav plugin ...`, dispatched at the
top of `main()` only when a verb follows `plugin`). **Nothing ever needs pip**: the `.deb` runs `python3 -sP`, often with
no pip, and PEP 668 refuses it anyway; nothing imports `packaging` either (version ranges are `manifest.matches`, `~=`
expanded in `store._satisfies`).

- **Restart semantics**: install writes a version directory (staged as `.installing-*`, renamed into place once
  `INSTALLED.json` is in it) and rewrites `active`; removal goes into `pending.json`. `main()` calls
  `apply_plugin_removals()` **after `load_settings` and before `load_keybindings`/`open_database`** -- the purge edits
  `keybindings.ini` and drops tables on the database file, whose schema fingerprints `Database.open` caches -- and
  reloads `SETTINGS` only when a purge edited `navigator.ini` (start-up cost). It also prunes versions that are not
  active and unfinished installs.
- **Purge is declarative**: the manifest's `[data]` is copied into `pending.json` at `mark_removal`, so no plugin code
  runs. Sections are cut from the ini text (header to next header), tables matched by `plugin_<id>_` prefix -- which is
  why ids have no `_`.
- **Dependencies** (`store.resolve`): `Requires-Dist` of the plugin wheel and, recursively, of each dependency wheel
  given; met by `environment()` (`importlib.metadata.distributions()`, which sees the `.deb`'s vendored
  dist-infos), else by a given wheel; a version different from Navigator's, or from another installed plugin's
  (`_others`, from the `INSTALLED.json` records), refuses. Extras-only needs skipped; markers noted, not evaluated --
  the index (phase 3) locks dependencies per platform instead. Two wheels writing one file refuse.
- **`check_safe`**: the store and its parent owned by the euid, not world-writable, group-writable only for the user's
  private group (Ubuntu's `umask 002`); the store makes its directories `0755` (`_make`). `store.active()` raises;
  `load_plugins` turns it into a problem line and loads no store plugin.
- Discovery: `Plugins.discover(store=store.active())` after `--plugin-dev`, before entry points; the record's
  `path_entry` is the version's `lib/`. Tests pass `store=` explicitly (the default is none), and
  `tests/test_plugin_store.py` builds wheels with its own `make_wheel` under per-test XDG directories.

## The plugin index (phase 3)

The client is `navigator/lib/plugins/index.py`. The index lives **in this repository**, a decision: a separate
repository was the first template and was dropped, since nothing needed it.
- **The entries** are in `plugin-index/entries/<id>.toml`, sent by plugin authors as pull requests;
  `plugin-index/README.md` covers submitting and reviewing.
- **The builder** is `tools/plugin_index/build_index.py`.
- **`tools/plugin_index/publish-gh-pages.sh`** follows the website script's pattern for `plugins/` alone:
  1. restore the live `gh-pages`;
  2. build with `--previous` set to the published `plugins/index.json`;
  3. sign with `GPG_KEY_ID`;
  4. refuse if any file outside `plugins/` changed (sha256 per file);
  5. make one parentless commit;
  6. push with `--force-with-lease` on the commit read.
- **`.github/workflows/plugin-index.yml`** has a PR job that builds and prints the report, with no secrets. The
  publish job runs on `master`'s paths, nightly and by hand. It has its own concurrency group, the "no release running"
  check from `site.yml`, and imports the key exactly as `release.yml` does.

**Signed with the release's own subkey** (`secrets.GPG_PRIVATE_KEY`, `vars.GPG_KEY_ID`). Navigator ships the public
half as `navigator/assets/plugin-index-key.asc`, a byte copy of `packaging/linux/repo/navigator-fm-archive-keyring.asc`,
which a test keeps equal: rotating the release key means copying it there too. The release and site publishers keep
`plugins/` as they keep everything that is not theirs (`plugins` is not among `build.py --own-names`). The publish
script was dry-run against a local bare repository: only `plugins/` changes, and a release pushed mid-run makes the
lease refuse ("stale info") with nothing changed -- status 75 then, and the workflow step runs it again over
what landed, three attempts (as the site's; `navigator-website`).

- **Schema 1** is in `index.py`'s docstring. A release's `locks` hold exact dependency wheels per `(python, platform)`.
  The builder's `collapse` makes one `any` lock per Python when every machine's list is the same pure wheels. The
  client never resolves: `Release.lock_for` (the machine's own lock, else `any`); `Entry.usable` keeps a release only
  when it speaks the API, fits the `navigator` range and has a lock here.
- **Fetching**: `addresses()` reads `[plugins] index` (extras, comma-separated), else `DEFAULT_INDEXES`
  (navigatorfm.org's `plugins/index.json`, then `yogsagot.github.io/navigator/plugins/index.json`, the same branch). Only
  `https://` and `file://` are fetched; `http://` is refused, since the index says what code to run. Responses are
  cached by ETag under `cache_dir()/plugin-index/`, and the next address is tried when one fails. **A bad signature
  is a failure, not a fallback.**
- **Signing**: `verify` checks with `gpg` in a throwaway `--homedir` (GOODSIG and VALIDSIG) against
  `navigator/assets/plugin-index-key.asc` (`*.asc` is in the package data). Where there is no gpg, the index is used
  on HTTPS and its sha256 pins, with a note saying so.
- **Install by id** (`index.install`): every wheel goes through `download(url, sha256)`, cached by hash and refused on
  a mismatch. A locked dependency Navigator already has at that version is skipped. Then `store.install_wheels(...,
  source="index:<id>", unreviewed=False)`. `updates()` offers only plugins the index installed. The CLI asks before
  file and URL installs, never for an id.
- **The builder** takes `Sources` (PyPI JSON / GitHub releases) and a `Locker` (`pip install --dry-run --report`, with
  Navigator's own requirements as constraints and excluded from the lock) as arguments, so its tests inject fakes.
  `--previous` reuses releases whose wheel address and sha256 are unchanged. A release is left out, with a line in
  `report.txt`, when:
  - its manifest's id or version differs from the entry's;
  - its markup is stale (`navml build --check` in a subprocess on the unpacked wheel; verified by hand);
  - it requires `navigator-fm`;
  - it has no lock anywhere;
  - it is newer than the entry's `reviewed`.

## Options > Plugins and *Restart now* (phase 4)

- **`navigator/lib/plugins/overview.py`** builds the rows the box lists: `gather(running, settings_path)` (on a thread)
  sets this run's records beside a fresh, import-free `Plugins.discover` of what the next start loads (`[plugins]`,
  the store minus pending removals). `Row.now` (`running`/`off`/`failed`/`incompatible`/`absent`) and `Row.next`
  (`on`/`off`/`failed`/`incompatible`/`removed`) give `Row.pending` (`on`/`off`/`removed`/`version`/""). Only `kind ==
  "store"` is removable.
- **`PluginsDialog`** (`widgets/setup/plugins_dialog/`, Saved links' layout): each button writes at once on a thread and
  reads the rows again; the state column shows the change waiting, else the state now (`state_text`). It answers
  `("settings", page)` (the plugin's `AddedPage`, found by `owner`) or `("restart",)`, which `Shell.plugin_manager`
  does once the box is down. **Ids `close` and `remove` are taken** (`Dialog.close`, `Widget.remove`): the buttons are
  `done` and `uninstall`. `PluginCatalogueDialog` filters `Index.search` as *Find* is typed (an effect over `find.value`
  and the cursor) and answers `("install", id, newest usable version)`. Installs go through `cli.install_from` /
  `index.install` inside `run_with_progress` with `loading.progress_box`. Store and index errors are shown as raised
  -- **English**, like `nav plugin`'s messages: those are not yet `tr()` strings.
- **`Navigator.restart()`** sets `restart_requested` and runs `_quit_asking(confirm=False)`, which now answers whether
  it quit: unsaved texts, background work and pending archives are still asked about; *Exit confirmation* is not. A No
  keeps it running, not restarted. `_autosave_desktop` saves the desktop in its own slot (`RESTART_DESKTOP =
  "restart"`, whatever *Autosave desktop* says). `main()` calls `restart_process()` after `app.run()`:
  `os.execve(sys.executable, [sys.executable, *sys.orig_argv[1:]])`, so `/usr/bin/nav`'s `-sP` survive, with
  `NAVIGATOR_RESTARTED=1`. `_restore_desktop` pops that variable, restores the slot once and forgets it
  (`desktop_state.forget`). `MARKER` is only in children's environment, so the already-running check passes.
- **F1's contents**: `pages.register_root(prefix, base, title)`; `pages.read(CONTENTS)` appends `## Plugins` (the
  dialog's title key) with a link to each root's `README.md` that exists, by its title. `_assets` passes the manifest's
  name. `TITLES` is in the registries fixture. The user's page is `docs/en/plugins.md` (Options > Plugins, the
  catalogue, `nav plugin`), linked from `docs/en/README.md`.

## Author tooling (phase 5)

- **`navigator/testing.py`** is where `FakeTerminal`, `Until`, `IDLE`, `LISTED`, `run_app`, `awaited`, `wait_until`,
  `handled`, `started` and `settle` live now, moved verbatim from `tests/conftest.py`, which re-exports them so every
  `from conftest import ...` works. It must not import pytest, since it ships. For plugin authors it adds:
  - `Sandbox(base)`, the suite's isolation as a context manager: XDG directories, `SETTINGS.reset()` with
    `on_error=crash` and `desktop_vfs=off`, an in-memory `DATABASE`, English, `HOOKS`/`UNDO` cleared, and modules
    imported from `sys.path` entries added inside it dropped on exit;
  - `plugin_app(package, strict=True)`: the real loader on the package's parent, filtered to that package, then a
    `Navigator` on a `FakeTerminal`.

  Neither snapshots the registries: `run_app` stops the app, which closes the plugin's `Host`.
- **`navigator/lib/plugins/authoring.py`**: `new(id, where, name=)` writes `files_for(...)` (a project whose own test
  passes) and runs `python -m navml build navigator_plugin_<id>` in a subprocess with the project on `PYTHONPATH`.
  `check(path, load=True)` returns a `Report` of errors, warnings and passes:
  - the manifest, and `compatible`;
  - `pyproject.toml`: the entry point under the id naming the package, no `navigator-fm` dependency, `plugin.toml`
    in package-data;
  - `navml build --check` in a subprocess;
  - `navml.translate.scan` against each `locales/*.toml` (gaps are warnings);
  - a real load and stop.

  CLI: `nav plugin new ID [--name] [--dir]`, `nav plugin check [PATH] [--no-load]`, which exits 1 on an error.

## The git plugin (`plugins/git/`)

The plugin system's large example and its proof, PyCharm's git tools. It is a separate distribution
(`navigator-plugin-git`) in the repository, never in Navigator's packages; `setup.py` takes `navigator*` only, which
is why it is at the top level and not under `navigator/`.
- **Layout:** `repo.py` is the git layer, blocking and parsing NUL-separated output. `graph.py` is the lane algorithm,
  with corners drawn after the lines so a longer line makes tees. Then come `log_window/` (BranchTree, CommitList with
  graph runs, FileList), `commit_window/`, `branches.py` (two `PopupMenu`s), `git_diff.py` (`DiffWindow` subclass,
  sides read by functions, Ctrl+R re-reads), the settings page and `styles/git.nss` (theme variables only).
- **The API it uses:** `sections`, `register_command` with `enables`/`refusal`, `add_menu_submenu`/`add_menu_item`,
  `register_keys` per key (a taken key is logged, not fatal), `register_key_table`, `register_window_kind` with async
  `make` (the repository found on a thread), `register_settings_page`, `contribute_context_menu`, the `file.saved` and
  `job.finished` hooks, catalogues and docs by convention.
- **Tests:** `plugins/git/tests` runs with its own `conftest.py`, which puts the project on `sys.path` and makes temporary
  repositories. It uses `navigator.testing.Sandbox`/`plugin_app` against real git; CI runs it and `nav plugin check`.
- **Published** via `plugin-index/entries/git.toml` (`repo:plugins/git`). `build_index.Web` builds the wheel once a
  version into `plugins/wheels/` with a `.source` digest beside it; changed code with the same version is a report
  line. `publish-gh-pages.sh` keeps every published file (wheels included) and allows new ones only under
  `plugins/wheels/`.
- **Found by running it end to end** (index built, `nav plugin --index file://... install git`, loaded from the
  store, Log opened): `cli.wants` did not skip `--index URL` before the verb. Fixed, with a test.

## Rules

- **`[plugins]` is not a typed settings section** on purpose: a `Section` needs a `doc` and `title` per setting, each a
  `tr()` key that `tools/i18n.py check` wants translated in all 64 catalogues, and no dialog shows these. Unknown
  sections survive saves in `SETTINGS.extras`, so `plugins.configured()` reads `enabled`/`disabled` from there. Make it a
  real section (and translate it) with the settings registry, not before.
- **A plugin never stops Navigator**: every call into one (`import`, `register`, `start`, `stop`, a hook handler) is
  caught, written to `errors.log` and the plugin dropped (its hooks too, `Host.close`). Before the screen is up the
  problem is also printed; after, `Navigator._start_plugins` toasts it.
- **`start` is spawned, never awaited in `on_start`**: `Application.run_async` awaits `on_start()` *before*
  `_main_loop()`, so awaiting there held the first frame for the slowest plugin and deadlocked one that waited on the
  loop (a dialog). A test: `test_a_slow_async_start_does_not_hold_up_the_first_frame`.
- **Discovery costs nothing at a warm start**: `importlib.metadata` is never imported at module level (~6.5 ms; `__main__`
  avoids it too) and `plugins.installed()` keeps the entry points in `cache_dir()/plugins.json`, keyed on the
  mtime of each `site-packages`/`dist-packages` directory on `sys.path` (installing or removing a package changes it;
  the current directory `python -m` puts first is left out, or every `cd` would miss). Warm: ~0.1 ms; cold ~11 ms.
  First frame on a pty measured against the commit before the plugin work: 267-283 ms before, 269-280 ms after
  (medians of 9, noise ~15 ms).
  A cached entry point is loaded by `_Point.load` (`module:attr`), without `importlib.metadata`.
- **`category` and `tags` in `plugin.toml`** (2026-12-09): the category is one of `manifest.CATEGORIES` (ids to
  English captions marked `tr_noop`, shown through `category_caption`), so the catalogue groups and filters by it and
  every language names it; tags are free, lower case, untranslated, at most 8. Both optional; the index carries
  them (schema still 1: an older Navigator ignores them, and a category it does not know reads as `other`), the
  builder takes them from the newest release's manifest. `Index.search(words, category)` matches tags too. The
  catalogue shows Category as a column only when the grid is wide (`CatalogueList.SORTS` is a property: a column's
  sort by position), else under the grid with the tags (`manifest.kind_line`, the Plugins box's too). A new
  category means a caption in all 62 catalogues -- keep the list short.
- **`platforms` in `plugin.toml`** (2026-12-28, for macOS): `manifest.PLATFORMS` (`linux`, `darwin` -- `sys.platform`'s
  words, `this_platform()` folding `linux*`), empty for every system. `compatible()` refuses the load with *made
  for linux; this is darwin*; the index builder writes a release's `platforms` only when it has some (schema still
  1: an older Navigator ignores the key), and `Entry.usable()` leaves out a release whose platforms exclude this
  system. processes, services, snapshots, vaults, packages and tags (Python has no xattrs on macOS) say `["linux"]`; cron does not (its crontab half
  works on macOS; its systemd half greys by itself when `systemctl` is missing).
- **Anything asking what "Navigator's Python has" reads `site-packages` only**: `store.environment()` too, the
  versions an install checks against. Reading all of `sys.path` took a running store plugin for a pip install and
  refused its update (*installed in Navigator's Python already (pip)*), and counted other plugins' bundled
  libraries as Navigator's own (2026-12-09).
- **Entry points are read from `site-packages` only** (`importlib.metadata.distributions(path=_site_packages())`),
  the same directories the cache's stamp watches. A store plugin's `lib/` holds its `.dist-info` and goes on
  `sys.path` when it loads, so reading the whole `sys.path` cached each loaded store plugin as a pip one too; the next
  start found no package for it and listed it twice, the copy *Failed* (`... is not an installed package`) and, as
  `overview.gather` took the last record of a name, the real one shown failed as well. Fixed 2026-12-09, with
  `CACHE_FORMAT` (bump it whenever what the cache holds changes: an old cache with the same stamp would be believed),
  the taken-id check moved before `_point_manifest`, and `gather` taking the first record of a name, as `get` does.
- **A failure is said first** under Options > Plugins' list (`PluginsDialog.failure`), and *Why...* opens
  `PluginReportDialog`: the reason and `errorlog.last_entry("plugin ID: ")`, the traceback the loader's `_fail`
  logged (context `plugin ID: loading/registering/starting`), read on a thread.
- **An id is `[a-z][a-z0-9]*`, no `_`** (`manifest.ID`): with one, `pro` would own `plugin_pro_x...`, what `pro_x`
  names, and *Remove with its data* of `pro` would drop `pro_x`'s sections and tables. Found when the purge was written.
- **Every name a plugin owns is `Host.prefix` (`plugin_<slug>`) or `plugin_<slug>_<x>`** (`Host.own`, `Host._named`):
  settings section, key table, window kind, stylesheet, help root, column, decoration, Markup format, Settings page.
  One rule, so none can take Navigator's names or another plugin's; changed from seven patterns in the review, while no
  outside plugin existed.
- **Hooks are declared** (`navkit.hooks.declare`, positional-only `name, doc`, so a payload key may be called `name`);
  subscribing to or firing an undeclared name raises `LookupError` with near matches. Declare in the layer that fires
  it: navml's in `navml/hooks.py`, Navigator's in `navigator/lib/plugins/hooks.py`, and **the module that fires a hook
  imports the declaring module** (`from ... import hooks as _hooks  # noqa: F401`) so the name exists with the caller.
  A test fails a hook with no doc or no payload.
- **`before` phase = `veto=True` only.** `await HOOKS.before(name, **data)` -> `Call`; `call.vetoed`, `.reason`, `.by`;
  handlers may change `call.data` and the caller **reads it back** (`request.sources = list(asked["sources"])`). A
  refusal is **never silent**: `hooks.refusal_text(call)` is the reason, else the owner's name, else the hook's --
  shown by `Manager._refused` (a toast) or the editor's and viewer's error box, all under existing `tr()` titles (no
  catalogue gap). **The file operations tell `after` with `HOOKS.fire`**, not `await HOOKS.after`, so an observer never
  holds up the panels' update.
- **Handlers run on the loop and outside reactive tracking** (`untracked()` in `Hooks._invoke`): a hook fired inside an
  effect (`Panel._apply` from `_rescan`) must not make that effect depend on what a plugin reads. `fire` from another
  thread is handed to `HOOKS.loop` (set in `Navigator.on_start`); `error_sink` is `errorlog.append`.
- **`before`/`after`/`fire`/`declare` take `name` positionally** (`/`), because `file.mkdir`'s payload has a `name`.
- **Undo is told, never asked**: `record=False` (which means exactly *Undo's run*) skips `before` -- a guard allowed
  the original -- but `after` fires with `undo=True` (`_run_copy`, `_run_erase`, `_after_renames(undo=True)`, Undo of a
  Trash move as `file.move`, Undo of F7 as `file.erase`), so an observer sees every change.
- **A request of pairs** (Synchronize, Undo of a move, Restore from Trash) gives `pairs=[(source, destination)]` in both
  phases, and its sources cannot be changed.
- **Plugin window kinds are consulted after Navigator's** (`desktop_state._window`'s last branch): a kind for a base
  class (`Window`) must not take a file manager.
- Tests: `_no_hook_subscribers` clears subscribers, `HOOKS.loop` and the sink, and **`_plugin_registries`** (both in
  `tests/conftest.py`) puts every registry back in place after every test -- add a new registry to its list. A test
  waiting for a file to exist must wait for the **`after` hook** when it asserts on it, or `NAVIGATOR_SLOW_THREADS` makes
  it fail.

- **A plugin's test must not import its components before `plugin_app`** registers the package: the `.nml` half is
  joined to the hand-written class only through `host.register_package` (navml's finder), so a class imported first is
  the bare half -- its markup's ids missing, building it raises, and a command whose handler builds it fails only in
  `errors.log`. Name a dialog by `type(a.modal).__name__` in an `Until`, or import inside an action after start.
- **A widget already has `name`** (and the other `Widget` attributes): a method of that name on a dialog is shadowed
  (`'str' object is not callable`). pdftools' merge box found it.

## Registering (step 3): `Host` methods and the module functions under them

Every `Host.register_*` records its undo, so `Plugins.stop` (or a failed `register`/`start`) takes it all away; each
checks that the name is the plugin's own (`Host._named`, `Host.own`: `plugin_<slug>` or `plugin_<slug>_<x>`, the slug
being the name with non-word characters as `_`).

| Host method | Registry | Notes |
|---|---|---|
| `register_command(cmd, async handler(app, command), enables=, refusal=, checks=)` | `navkit.commands.extend` / `EXTENSIONS` | Consulted by `commands.target` **only when no widget on the chain has the command's handler**, so it cannot take over a command Navigator runs. `target` answers with a `_Runner`; `run`, `checked` and `disabled_reason` know it. What the functions raise is reported (`HOOKS.report`) and means no / nothing / done. Menu items, keys and the palette find it like any command |
| `register_keys(cls, {key: cmd})` | `commands.add_keys` / `_ADDED` | **Fills free keys only** (`KeyTableError` otherwise); `key_table` applies `_ADDED` with `setdefault` after a class's own or overridden table, so a user's rebinding and `keybindings.ini` always win. Not in Options > Key bindings |
| `register_key_table(title, cls, name="")` | `keybindings.register_table` / `TABLES` | section `own(name)`, `cls` at the top of its module; applies that section of the file at once. `read()` stays silent about an unknown `plugin_*` section, and `write()` keeps one as it was (`_absent_plugins`), so a plugin absent when the dialog saves keeps its keys |
| `register_section(cls)` | `settings.register_section` / `SECTIONS` | rebinds the module's `SECTIONS`, `setattr`s `SETTINGS`, replays `SETTINGS.extras[name]`; `unregister_section` puts the values back into extras as text. Not in a setup dialog |
| `register_window_kind(name, cls, save, make)` | `desktop_state.register_kind` / `KINDS` | kind stored as `own(name)` (`plugin_` required), consulted only for a window no built-in kind is -- **except** a kind whose class is a plugin's subclass of a built-in kind's class (the projects plugin's `ProjectWindow(EditWindow)`), asked first so it is not kept as an editor (`_kept_by_plugin(within=)`, 2026-12-10), state under `"plugin"` (must be JSON; checked with `json.dumps` when saved). `make(desktop, state)` returns an **unopened** window, may be `async`; `_plugin_window` opens it. Errors cost that window only. **`Navigator.on_stop` saves the desktop before stopping the plugins**, because stopping unregisters the kinds. A window of a plugin that is not loaded is dropped, and the next save does not bring it back |
| `register_stylesheet(name, Path or text)` | `scheme.register_sheet` / `PLUGIN_SHEETS` | loaded after the theme and before the user's palette, in `load_scheme` and `theme_sources` (Options > Colors). **Call it in `register`**: a scheme already made is not made again. A sheet that will not read or parse (`StylesheetError.filename` names it) is dropped into `SHEET_PROBLEMS` and `errors.log`, the rest load |
| `register_help(base)` | `pages.register_root` / `ROOTS` | pages named `plugin_<slug>/...` read from `base/<lang>/...`, English the fallback; topic ids and screenshots work; the contents page does not list them |
| `add_menu_item/submenu/line(menu, ...)` | `MenuContainer.add_*` | removed again when the plugin goes; call from `start` (the menu exists). **A menu of the bar is never added to directly**: `Host._home` puts the entry in that menu's *Plugins* submenu (`_plugins_submenu`: made under a line on first use, `plugin_items` marks it, dropped with its line when the last entry goes) -- the rule the user set 2026-12-09, plugins do not litter the menus. Deeper submenus (`file_rename_tools`) are added to as they are. **`in_place=True`** (2026-12-10) skips `_home`'s Plugins submenu: for a first-party feature moved out of the base that keeps its old place (Disk > *Directory sizes*); the user judges each move, and stand-alone departure windows still go to *Plugins* |
| `add_game(caption, Command, key)` | `_games_submenu(menu.system, menu.game_item)` | ≡ > *Games*, made in DN's *Game* item's place (hidden) when a plugin first adds a game, *Navigator's game* first (Alt+F9); *Game* back when the last plugin game goes |
| `register_package(pkg)` | `navml.register` + `i18n.register_package` | step 1 |

### The domains (step 4)

| Host method | Registry | Notes |
|---|---|---|
| `register_scheme(scheme, module, sign=, name=, hint=, as_written=, caption=, connect=, edit=, shell=, manager=)` | `sessions.register_scheme`: `SCHEMES`, `PROTOCOLS`, `EXTRA_HINT`, `location.AS_WRITTEN` (now a `set`), `LINK_ENTRIES`, and with `manager` `link_manager.FAMILIES` (`add_family`/`remove_family`) | `module` has `available()` and `connect(site, answers)`. A `caption` (a `LinkEntry`) lists the protocol where Navigator's are: the Alt+F1 box's *Link* (`link_section`), Utilities > Link and, with `shell`, Utilities > Remote shell -- both by **fillers** (`shell/links.py` `fill_link_menu`/`fill_shell_menu`, File > Projects' pattern: add a line and the items, take out what was added before; installed and run once in `Shell.mounted` for the palette; nothing at all with no entry, so the menus' exact-list tests hold), commands `PluginLink(scheme)`/`PluginShell(scheme)` (dataclasses, **no `title`**: a class title is a catalogue key) -- and Saved links' *Add* (before GVfs/KIO, which stays last). A caption needs `connect` (the plugin's box, `Shell.navy_link` → `go_remote`) or `manager` (the generic `LinkManagerDialog` with a `Family(scheme, (scheme,), history="plugin_<scheme>")`; `family_of` finds it by schemes). `edit` is the plugin's box for a saved link: `links_dialog.ask_plugin_profile` (`NO_PLUGIN_BOX` when none), used by `LinksDialog._ask` and F2 in the Alt+F1 list. `shell(location) -> argv` is what `remote_shell.command` runs (needs `manager` to pick the place); `title` falls back to the sign. `ConnectDialog.titles` gives a plugin scheme `"{protocol} link"` for both, an existing key. `unregister_scheme` closes that scheme's open connections and drops its family. `closes(code)` (needs `shell`) is `LinkEntry.closes`, asked by `remote_shell.ended_well` for a plugin scheme (else `!= 255`). `live()` (needs `manager`) goes to `link_manager.LIVE_PROVIDERS` via `add_family(live=)`, making the `Family` live; `live_targets` calls it on a thread. `ExecDrive.argv(words, *, stdin, where)`: `_run`/`_start` pass the location, so a drive whose other end is in its path (k8s's pod and container) picks it |
| `register_archive_reader(kind, sniff(path, head512), open(path, job), masks=)` | `archive.register_reader`: `READERS`, `READ_ONLY_KINDS` (now a `list`), `filetypes.add_archive_masks` | asked **first**, in `archive._open`; `open` returns a `members.ListedArchive` (read-only, so the plugin gets listing, reading, extract and test for free); a failing `sniff` is "no", a failing `open` is `NotAnArchive`; `masks` extend the `archive` file type so Enter goes inside |
| `register_opener(masks, async open(manager, path) -> bool)` | `navigator.lib.config.openers.OPENERS` | asked at the top of `Shell._open_here` (Enter on a file that is not a program, on the disk), before `run_associated(EXTENSIONS)` and the desktop; False or a raise (reported) passes it on. It beats the user's `extensions.ini`, so a plugin gates it with a setting of its own. In `_plugin_registries` |
| `register_viewer(masks, async open(manager, place) -> bool)` | `navigator.lib.viewer.registry.VIEWERS` | asked at the top of `Manager.view` (not Alt+F3, not an asked-for mode); False or a raise passes the file on. `masks="*"` plus a sniff of the first bytes on a thread is how the binaries plugin takes files with no extension. Showing data as a tree: `structured.from_python(value, format="json")` (lazy branches) in `StructWindow(..., kind_name=)` (Window > List's name for a kind `FORMAT_NAMES` lacks) |
| `register_markup_format(name, masks, render, label=, short=, limit=)` | `registry.MARKUP_FORMATS` | name becomes `own(name)`; `limit` (bytes, 0 = `RENDER_LIMIT`) is what `MarkupView.can_render` holds it to -- a zipped document with pictures is past 4 MiB; found by `markup.format_for` (what `MarkupView.format_by_name` calls) **after** the built-ins; `markup.renderer`, `label_for`, `limit_for` and the Options label know it, and so does the `preview` plugin's split preview (`preview_view.preview_format`, any format F3 lays a text out in; its refusal still says "Markdown and HTML", left unreworded to open no catalogue gaps) |
| `add_config_layer(file, text or Path)` | `associations.add_layer` / `LAYERS` | for `extensions.ini`, `viewers.ini`, `editors.ini`, `quickrun.ini` (through `associations.read`), `highlight.ini` (`read_rules`), a plugin's own registered *layerable* (the `lsp` plugin's `lsp.ini`, its `config.read`) and `macros.ini` (`macros.read`: layered sections marked `MacroSection.layer`; `macros_for` drops a layered macro whose name a user's matching one has): sections **after** the user's, so theirs win; `layer_revision` is part of those two readers' cache stamps. A layer that will not parse or read is reported and left out |
| `register_config_file(name, template, layerable=True)` | `associations.register_file` / `TEMPLATES`, `LAYERABLE` | **named as the user knows it** (`lsp.ini`), not `own()`'s way -- the one exception, since the file is the user's and keeps its name across the move from base; refused for a name of Navigator's own or one with `/`. Seeded at once (`seed`, an `OSError` reported) and by `Shell.edit_associations` when it has gone; *layerable* appends it to `LAYERABLE` (a tuple, rebound). `unregister_file` drops the template, the layers and the name; the file stays |
| `register_panel_column(key, heading, width, text(entry), default=, caption=)` | `panel_extras.COLUMNS` | dropped first when narrow; `Painting.column_text` is the one place a row, the info panel and the tooltips ask; `REVISION` is a reactive the `detail_columns` computed reads so a late add repaints. Shown by `column_shown(column, wanted)`: its key in the panel's `columns`, or `default` and no `-key` there -- an unticked one is stored as `-key` in the same frozenset, so `directory_settings`, the saved desktop and `ColumnsDialog._kept` keep it while the plugin is away. *Columns Setup* appends a box each (`caption` or `heading`), growing `show.height`/`modal_height`; *Full* is `full_columns()` |
| `register_panel_sort(name, caption, key(entry), column=)` | `panel_extras.SORTS` (`PanelSort`) | the mode is `own(name)`. `known_sort(mode)` (built-in, registered, or **any** `plugin_…` string -- kept while the plugin is away, listed by name meanwhile) replaces every `SORT_MODES` check (`modes.py`, `directory_settings`, `desktop_state._seed_panel`, `panel_state`). `order_entries` sorts by `sort_value` (`(value is None, value)`, a raise reported and None) then name; a `TypeError` between values falls back to names. Drives sort in their own scan (and the root helper cannot see plugins), so `Panel._read_location` re-sorts on the scan thread when the mode is a plugin's. Alt+B (`sort_orders`, `all_sort_captions`), the tooltip (`sort_caption`), the arrow and a title click (`sorts_for_column`) know it; Alt+S keeps a plugin mode when its radio is untouched (`_kept_sort`; it used to crash on `SORT_BY.index`) |
| `register_panel_annotator(name, annotate(location, entries), needs=)` | `panel_extras.ANNOTATORS` (`Annotator.needs`, `wanted(columns, sort)`) | run on the scan thread in `Panel._read_location` (before the plugin re-sort) and by `restat_found` for a *Find:* listing (location None); each guarded, reported, the others still run. Data goes in `DirEntry.extra` (a new slot, None until used). `Host.request_repaint()` bumps `REVISION` for a plugin's own slow cache. With `needs` (column keys / sort modes) it is skipped unless the panel shows one or sorts by one: `Panel`'s scan reads `shown_columns` **tracked** only while `panel_extras.wants_columns()`, so ticking the column re-reads; `_read_location(columns=)` and `restat_found(columns=)` pass them to `annotate(..., columns=, sort=)` (None = run) |
| `register_panel_decoration(key, mark(panel, entry) -> (char, class), when=)` | `panel_extras.DECORATIONS` | one cell each, left of the git letter, painted in `Panel::git` with the class; counted in `Painting.git_cells` (which now means *all* cells at a name's end), so every layout that reserved the git letter reserves them |

### The editor (2026-12-10/11)

The API the `lsp` plugin (`plugins/lsp/`) and the `preview` plugin
(`plugins/preview/`, Navigator's own until 2026-12-11) are built on; guide
`devdocs/guides/en/17-editor-extensions.md`, rules in the `navigator-editor` skill.

| Host method | Registry | Notes |
|---|---|---|
| `register_editor_extension(name, cls)` | `navigator.lib.editor.extensions.EXTENSIONS` / `OWNERS` | an `EditorExtension` subclass; one instance a text on `EditBuffer.extensions` (made by `FileEditor.follow_extensions` on a **running** desktop, dropped by the last view's `leave_extensions`, a rename, or `wants` saying no). `EditBuffer._tell` hands every change, undo's included, as a `TextChange` with its text (`tell`, each call guarded and reported). Marks: `marks()` merged by `marks_of`, painted (underline), `LineGutter`, `tooltip_at`; `refresh(buffer)` bumps every view's `marks_seen` and posts `WakeEvent`. A plugin never unloads while running, so `unregister` leaves live instances |
| `register_widget_command(cls, cmd, async handler(widget, cmd), enables=, refusal=, checks=)` | `navkit.commands.extend_class` / `CLASS_EXTENSIONS` | **installs an `on_*` function on the class** (`__navkit_extension__` marks it), so emit, keys, menus and `getattr` find it; refused when the class already has that handler. `target`, `disabled_reason` and the `Widget.refusal`/`checks` defaults ask the extension through `ClassRunner` (a subclass's override reaches it through `super()`). `unextend_class` deletes the function. `tests/conftest.py` undoes class extensions after each test |
| `register_editor_pane(name, make(window), refusal=, replaces=)` | `navigator.widgets.editor.panes.PANES` | see the `navigator-editor` skill, *Panes*; `replaces` lets a saved old name find it |
| `add_editor_option(make(editor))` | `option_items.EDITOR_OPTIONS` | asked when an `EditWindow` builds its strip (`editor_items`), shown before the file type; a raise is reported and left out |
| `contribute_context_menu(cls, add, in_place=True)` | navml `context_menu.CONTRIBUTIONS` directly | `add` gets the box itself, not the shared *Plugins* submenu: the lsp plugin's *Language server tools* submenu is placed `after=GotoLineNumber` this way |

The viewer's side is a library, not a registry: `navigator.lib.viewer.markup` (`format_for`, `render`, `limit_for`,
`label_for`, `laid_row`; `MarkupView` and `file_viewer.helpers` delegate to it) and
`navigator.widgets.viewer.layout_view.LayoutView` (reactive `page`, not `layout`: that is `Widget.layout()`).

### Games' best scores

Not a `Host` method: `navigator/lib/utilities/scores.py` (`Board(model, better=, keep=10)`: `top`, `place_for`,
`enter`, ties after by `seq`, a blank name `Anonymous`; `Column`, `time_text`) and
`navigator/widgets/game/best_scores_dialog/` (`BestScoresDialog(columns, entries, highlight, empty=)`, a label a column
as `TopTenDialog`; `ask_name(app, history=)` is `WinnerDialog` with its own history and title). They add no caption of
their own (the box's headings are the caller's, translated with `tr` when shown), so the base catalogues need nothing.
The game plugins' models are imported from their `_nml` module: `Plugin.models` is read at import, before
`register_package` joins the plugin's components (and `navml build` imports the package too). Tests:
`tests/test_scores.py`.

### Undo

`Host.push_undo(entry)`: a `undo.PluginEntry` subclass (frozen dataclass: `owner` = the plugin's name, `description` the
question, `done` the toast, empty for none) with `async undo(manager, panel) -> PluginEntry | None` (the remainder,
pushed back). `UndoTrash.undo` duck-types it (`callable(entry.undo)`, last branch); a raise is reported and the record
dropped, not pushed back for ever. `manager.undo_landing` places the cursor. The first push registers
`on_close(UNDO.drop_owner(name))`: a stopped plugin's records would call dead code.

### Popups and Settings pages (step 5)

| Host method | Registry | Notes |
|---|---|---|
| `contribute_context_menu(host_cls, add(host, menu))` | navml's `context_menu.contribute` / `CONTRIBUTIONS` | *menu* is the right-click menu's shared *Plugins* submenu (`Plugi~n~s`; the bar's is `Plu~g~ins`: P is taken in both), wrapped in `_SharedMenu`, which drops an anchor naming one of the host's own entries and a leading line, so an older plugin's `after=` still lands. **One point for every right-click menu**: `open_context` (both `open_on_click` and `open_on_key` go through it) runs the contributions whose class the host is, after the host built its menu, so `after=`/`before=` may anchor on the host's own entries -- which differ with what is under the cursor (a panel on `..` has no *Copy...*: an anchor that is not there raises `LookupError`, reported, and that contribution's entries are taken out). What was added is removed **when the box closes**, because `ContextMenuHost.context_menu` returns a child the host keeps. The chosen command runs from the host, so a `register_command` extension works anywhere. A host that builds its own popup without `open_context` (none found) would not get them |
| `register_places(provider() -> [(caption, place)])` | `bookmarks.register_places` / `PLACE_PROVIDERS` | called **on the thread** `choose_bookmark`'s `look` runs on; items go above *Link*, captions as written (their `~hotkey~` the plugin's, not escaped); chosen, the panel goes there as a bookmark does (`_go_to` for `scheme://`) |
| `add_user_menu(text or Path)` | `usermenu.add_layer` / `LAYERS` | `usermenu.layered(menu)` appends the items after the file's own, a line between, on a thread in `Shell.user_menu` -- local or global file alike. Not when neither file exists (that is still *File not found*) |
| `register_settings_page(id, make(), sections)` | `navigator/widgets/setup/added_pages.py` (`register_page`, `ADDED_PAGES`, `all_sections`) -- not in `settings_dialog.py`, a component half whose generated `.pyi` hides module functions | id `own(id)`; `SettingsDialog.__init__` builds each with `make()` and `tabs.add`s it after Navigator's (tab caption = the page's `title`; no tooltip -- `TabView.tooltips` is a bound live caption list); `page()`/`accept()` know them; `Shell.settings` saves `all_sections()`, and `Shell.setup` skips a section no page answered (a page that failed to build). A page that raises in `accept` costs its own values |

**The file manager's own operations, for a plugin** (not `Host` methods: `app.shell.active_manager`'s):
`Manager.apply_attributes(request, title=, untag=)` is Alt+E's work split out of `Opening.change_attributes` (which
now calls it) -- `file.attributes` before/after, `_watch_job`, *As root*, both panels re-read; it returns the sources
changed, `[]` on a veto. `Manager.show_listing(panel, title, entries, keep_order=)` wraps `FindListing` and
`_way_back`. `Manager.watch_job(work, job, make_box, refresh, answer=, title=, abort=)` is `_watch_job` with
`WriteAsked` answered by `hooks.answer_write` (photos' transform). `Manager.multi_rename(panel, items=, rule=)` and
`MultiRenameDialog(rule=)`: a preset rule, not saved as the session's (`keeps_rule`). `multirename.Item.fields`
(`compare=False, hash=False`) feeds `[F:name]` (`_FIELD`; `/` and NUL made `_`): the music plugin's tags. The tags plugin writes `user.xdg.tags` through the first and shows *Find by tag* with the second
(`tests/test_manager_plugin_api.py`). **An undo record's `owner` is `Host.name`, the manifest's id**, not
`Plugin.name` (the manifest's display name): `push_undo` raises otherwise, which a plugin's spawned task reports
only to `errors.log`.

There is deliberately **no window-by-name registry**: `app.shell.desktop.open(window)` already opens a plugin window, and
`register_window_kind`'s `make` covers restoring one.

## Where each hook fires

| Hook | Fired from |
|---|---|
| `file.copy` / `file.move` (veto) | `Copying._run_copy` (before when `record`; after always, `undo=not record`); `file.move` also from `UndoTrash.restore_trash` (before and after) and `_undo_trash` (after, `undo`) through `_told_restored` |
| `file.erase` (veto) | `Erasing._run_erase` (before when `record`, after always); `_undo_mkdir` (after, `undo`) |
| `file.mkdir` (veto) | `make_directory_in` (wrapper over `_make_directory_in`); a veto returns None, as a declined *As root* does |
| `file.rename` (veto) | `Renaming._rename_entry` (before the `/` rule, so a plugin's name is held to it) and `multi_rename` (before); `_after_renames` (after, `undo` from `_undo_renames`) |
| `file.link` (veto) | `Links.link_entries`, after the dialog (before), its `finally` (after) |
| `file.attributes` (veto) | `Opening.change_attributes`, after the dialog (before) and the job (after); payload `request` is the `AttrRequest` |
| `file.write` (veto) | The editor and viewer on the loop: `hooks.ask_write` / `told_written` in `EditWindow._write_or_root` (F2, Save as), `write_block` (^K W), `FileWindow.store` (hex edits), `viewer_host` Save as. **The workers from their thread**: `hooks.asker(job, origin)` gives `uucode.encode`/`decode`, `splitfile.split`/`combine` an `ask_write(paths, exists)` (None when nobody listens: no round trip) that puts a `WriteAsked` through `Job.ask`, answered on the loop by `answer_write` in `Encoding._answer_uu_question`; a refusal raises `WriteRefused` (a `ValueError`, said by `_run_uucode` as a failure) before a byte is written. Each worker asks once with every path, after its own overwrite questions: UU decode in `_Decoder.finish` (names come from inside the file). Written through a staging directory (another drive, *As root*), `Encoding._staged(origin=...)` asks with the **final** paths before `put_files`. `_run_uucode(origin=...)` tells `told_writes(written)`. Encryption, text conversion and checksum files know their targets before any work, so `Encoding._plugins_write(targets, origin)` asks on the loop (`ask_writes`, each target's existence looked up on a thread only when a plugin listens): encrypt/decrypt their plans' targets, text conversion every planned file (rewritten in place: one that turns out to need nothing was asked of too, but is not told after), checksums the one list or each `name.<ext>`. *Delete originals* is a `file.erase` |
| `file.saved` | `Shell.on_file_saved` |
| `job.finished` | end of `Copying._watch_job` |
| `panel.directory_changed` | `Panel._apply`, only when the listing differs from the last (`where != previous`) |
| `panel.selection_changed` | `Panel._announce_selection`, an effect on `marked` |
| `settings.saved` | `Settings.save` |
| `editor.opened` / `editor.closed` | `Extending.follow_extensions` (a text's first view on a running desktop) / `leave_extensions` (its last view leaving), at most once each per buffer (`extending._ANNOUNCED`) |
| `history.cleared` | `navigator.__main__.clear_histories` (at the start, when Startup's *Clear History* is on), after Navigator's own lists lost their unpinned entries; the projects plugin empties its projects |
| `drive.connected` / `drive.lost` | `SessionManager.connect` / `close` (threads: handed to the loop) |
| `window.opened` / `window.closed` | `Desktop.open` / `close_window` (every way off the desktop) |
| `dialog.opened` / `dialog.closed` | `navml` `Dialog.execute`, before `overlay` and in its `finally`; every modal `Dialog`, not `PopupMenu` (a plain widget). `Host.each_window` / `each_dialog` are built on these two |

## What is still closed (later steps)

A tooltip on a plugin's Settings tab. Deliberately left: the single-slot `CLIP.listener` / `BACKGROUND.listener` /
`input_tap`, replacing Navigator's widget classes.
