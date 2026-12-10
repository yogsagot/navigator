---
name: navigator-projects
description: The projects plugin's File > Projects (plugins/projects; Navigator's own until 2026-12-10, still in its place; base seams FileEditor's keeps_files and the history.cleared hook) -- a folder (local or on any drive) opened as a project: ProjectWindow (the plugin's project_window/, an EditWindow with a ProjectTree on the left, a draggable divider and navml's TabStrip over the text), one FileEditor whose text is swapped per tab by FileEditor.park/resume, ProjectTab (buffer, view state, lock, use_set/unsent), closing tabs and the window, Ctrl+F2, Save as; navml/widgets/tab_strip/ (TabStrip, TabItem, TabSelected/TabClosing/TabMoved, CloseTab/CloseAllTabs/CloseOtherTabs); navigator/widgets/tree/project_tree/ (files and directories, list_place); the Project model and navigator/lib/config/projects.py (record, open_project, the list via FileHistoryDialog); desktop kind "project". Use when changing projects, their window, tree or tabs.
---

## Now the `projects` plugin (2026-12-10)

**File > Projects moved out of Navigator into `plugins/projects/navigator_plugin_projects/`**: where this skill says
`navigator/widgets/editor/project_window/`, `navigator/widgets/tree/project_tree/`, `navigator/lib/config/projects.py`
or `navigator/models/project/`, read the plugin's `project_window/`, `project_tree/`, `projects.py` and `project/`.
Its commands (`OpenProject`, `OpenRecentProject`, `ProjectList`, `ProjectFocus`) are its `commands.py`; its help is
its `docs/CODE/README.md` (topic `plugin_projects/README.md`), its picture its `screenshots.py`. What changed:

- **The menu keeps its place**: `add_menu_submenu(menu.file, "Pro~j~ects", after=menu.file_edit, in_place=True)` in
  `start`, its `filler` `projects.fill_menu` as before (no `file_projects` id any more).
- **The record is the plugin's table** `plugin_projects_project` (a plugin's tables are `plugin_ID_...`). Navigator's
  old `projects` table is read once by `adopt_navigator_records()` in `start` while the plugin's is empty, never
  written or dropped.
- **The saved desktop**: `register_window_kind("project", ...)`, stored as `plugin_projects_project` with
  `{"place": key}`. `ProjectWindow` is an `EditWindow`, so `desktop_state._window` asks a plugin kind whose class
  subclasses one of Navigator's own kinds' classes **first** (`_kept_by_plugin(within=)`). A desktop saved before
  the move has a `kind: "project"` entry, which is now skipped.
- **What Navigator still knows**: `FileEditor._editor_for` opens go-to-definition's file through the window's
  `open_file` when the window has `keeps_files` (the plugin's `ProjectWindow` sets it) -- no import of the plugin;
  `clear_histories` fires `history.cleared`, which the plugin answers by deleting unpinned projects. navml's
  `TabStrip` and its colours stay Navigator's; `ProjectTree`'s colours are the plugin's `styles/projects.nss`.
- Tests: `plugins/projects/tests` (the window, the record seams, and the editor's split preview and language server
  in a project, against Navigator's `tests/lsp_fake_server.py`).


# Projects

**A departure, asked for**: DOS Navigator had no projects. A project is a folder opened from *File > Projects >
Open...* (Alt+T's `ChangeDirDialog`) or *List...* (`FileHistoryDialog` over the `Project` model). F4 from a panel is
unchanged: files reach a project only through its own tree (asked for; see the *explicit, not panel-implicit* rule).

## The window

- `ProjectWindow(EditWindow)` (`navigator/widgets/editor/project_window/`). The base window got four properties for it:
  `area_left`/`area_top` (where the gutter and text start; the info line and horizontal bar follow `area_left`) and
  `shows_text` (False hides the editor and everything that reports on it, while no tab is open), and the class
  attribute `follows_file_place` (False: a file's record never moves or resizes the window, and the window is not
  *Store editor position*'s rectangle). A plain Edit window is unchanged by them.
- **One `FileEditor`, swapped**: every place that reads `window.editor` / `parent.editor` (info line, find bar,
  *Editor* menu, F2, `save_all`, `external.py`) works on the tab shown. A tab switched away from is
  `FileEditor.park()`ed -- buffer (undo, save point), `VIEW_STATE` + `PARKED_STATE` and the file **lock, which stays
  held while the tab is open** -- and `resume()` puts it back. The window's `use_set`/`unsent` (a fetched copy from
  another drive) move into the `ProjectTab` with it.
- **Releasing a parked tab shows it first** (`_release`): history, unlock, `_leave_buffer`, `let_go` all read the
  editor, so closing or saving a tab that is not shown selects it, acts, and goes back.
- `ask_to_close` asks about each unsaved tab in turn; `close()` writes the project record, releases every tab, then
  calls `Window.close` directly (not `EditWindow.close`, whose one-file cleanup is per tab here).
- *Save as* re-points the tab (`on_file_saved`), and a file the tree may not list rereads it; the event returns False
  so panels still hear it.
- The divider is a transcription of Manager's (`sides.py`): `dispatch_mouse` takes hold first, `tree_width` follows
  the drag, double-click resets to a quarter; drawn in `render_after` with `┬`/`┴` (`╤`/`╧` on a double frame).
  `area_top` is 3: the strip on row 1, a line under it on row 2 (`├`…`╢`, also `render_after`), then the text; the
  vertical scroll bar starts at `area_top`. The shown tab has Settings' current-tab colours: a button's, a focused
  button's while the window is active (`ProjectWindow:active TabStrip::tab:selected`).
- Keys (table `project_window`): Ctrl+Tab / Ctrl+Shift+Tab (`NextTab`/`PreviousTab`), Alt+F1 `ProjectFocus`. The
  tree's table `project_tree`: Ctrl+R `Rescan`, Ctrl+H `ToggleHidden`.

- A split preview (`navigator-editor`, *Split preview*) is the base window's: its divider is `EditWindow`'s and
  ProjectWindow's mouse overrides fall through to it; each tab keeps its own choice.

## TabStrip (navml)

Python-only, generic: `items` (a tuple of `TabItem`; replace it), `current`, `first`. Emits `TabSelected`,
`TabClosing` (the `×`, which only *asks*), `TabMoved` (a held tab dragged past half a neighbour); the window acts.
Right-click menu builds `CloseTab(i)`/`CloseAllTabs()`/`CloseOtherTabs(i)` at run time and runs them from the strip
outward. Painted in one `draw_runs` call. Styles: `TabStrip::tab`, `::close`, `::mark`, `::arrow` (`:selected`).

## ProjectTree

`TreeView` over `list_place(place, hidden, files=True)` (shared with `DirectoryTree`'s directories-only listing):
directories, then files, case folded; a file is a leaf with `node.is_file`. Enter/double-click on a file emits
`ChosenEvent` (handled as `on_tree_chosen`), on a directory toggles. `open_branches()`/`reopen()` keep what is open
across `reload()` and in the record.

## The record

`Project(FileRecord)` (`projects` table): `path` is `projects.key_of(place)` -- absolute local path or a URL --
never `FileRecord.key_of`, which would mangle a URL. `data` is JSON `{version, tabs: [{place, state}], current,
tree_width, show_hidden, branches}`; a tab's `state` is `EditWindow.desktop_state()`'s shape. Written on tab
open/close/move, divider release, window close and quitting (`file_history.remember_windows`, Alt+X's step,
calls `remember_project` beside `remember_history`: without it every place since the last tab change was lost,
the shown tab's and which tab was shown -- `test_quitting_keeps_every_tab_s_place`), whatever *Track editing
history* says; cleared (unpinned) by
`clear_histories`. File > Projects ends with the last five (`projects.fill_menu`, run through navml's
`SubMenu.filler` just before the bar opens the box; entries run `OpenRecentProject(key)`). A saved desktop keeps `{kind: "project", place}` and reopens through `open_project`, which
connects a remote place first (`Shell.reach`).

## Tests

`tests/test_project_window.py` (tabs, closing, drag, divider, reopening, a project on `MemoryDrive`) and
`tests/test_tab_strip.py`. Screenshot scene `project`.
