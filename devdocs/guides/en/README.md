# Programming guides

Each guide is short on prose and long on code. Read them in order the first time: each builds on the ones before.
Names link to the [library reference](../../reference/README.md).

## navkit: the application core

1. [Overview](01-overview.md) -- the three layers, the repository, a first application
2. [The event loop](02-event-loop.md) -- one asyncio loop, batches, effects, frames, tasks and threads
3. [Widgets](03-widgets.md) -- geometry, painting, focus, input, the widget tree and its lifecycle
4. [Reactive values](04-reactive.md) -- `reactive`, `computed`, `effect` and bindings
5. [Events, commands and keys](05-events-commands-keys.md) -- emitting events, commands, key tables, the key bar
6. [Stylesheets](06-stylesheets.md) -- `.nss`, the cascade, parts and style properties

## navml: markup and the widget library

7. [The `.nml` language](07-nml-syntax.md) -- a document from top to bottom
8. [Components](08-components.md) -- markup and Python halves, `navml build`, mixins
9. [Dialogs and controls](09-dialogs-and-controls.md) -- building a dialog, running it, reading its answer
10. [Windows and menus](10-windows-and-menus.md) -- the desktop, windows, the menu bar, context menus
11. [Widgets from Python](11-widgets-from-python.md) -- creating, changing, binding, removing and closing in code
12. [The database](12-database.md) -- models, queries and model documents
13. [Translation and right-to-left text](13-i18n.md) -- `tr`, catalogues, painting text the bidi-safe way

The [widget showroom](widgets/README.md) has a page for every shared widget: a picture, the markup, the same in
Python, its properties and keys.

## Navigator: the file manager

14. [Inside Navigator](14-navigator-app.md) -- the application, panels, commands, settings, file operations, drives
15. [Writing a plugin](15-plugins.md) -- a plugin from `plugin.toml` to a registered command
16. [Testing](16-testing.md) -- running an application headless and asserting on it
17. [Extending the editor and the viewer](17-editor-extensions.md) -- editor extensions and their marks, commands on
    the editor, panes beside the text, rendering as F3 does
