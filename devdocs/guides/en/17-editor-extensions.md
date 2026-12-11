# Extending the editor and the viewer

A plugin reaches into F4's editor in four ways: something that follows each text (an **extension**), **commands**
the editor runs itself, a **pane** beside the text, and an item on the bottom frame's **option strip**. F3's Markup
view lends its renderers and its painter to all of them. The `lsp` plugin's language server client
([`plugins/lsp`](../../../plugins/lsp/README.md)) and the `preview` plugin's split preview
([`plugins/preview`](../../../plugins/preview/README.md)) are built on nothing else, so they are the long examples. [PLUGINS.md](../../../PLUGINS.md) lists every call.

## An extension follows a text

Subclass [`EditorExtension`](../../reference/navigator/lib/editor/extensions.md) and register the class. The editor
makes one instance for each text that the classmethod `wants` accepts, shared by the text's views (Window > *New
view*), and tells it what happens:

```python
import re

from navigator.lib.editor.document import Pos
from navigator.lib.editor.extensions import EditorExtension, Mark
from navigator.plugin import Plugin

TODO = re.compile(r"\bTODO\b")


class Todos(EditorExtension):
    """Every TODO in a text, marked."""

    @classmethod
    def wants(cls, editor) -> bool:        # asked on the loop: cheap, no disk
        return editor.path is not None and editor.path.suffix in (".py", ".md")

    def opened(self, editor) -> None:      # the first view on a running desktop
        self.found = self._scan()

    def changed(self, change) -> None:     # after every edit, undo and redo
        self.found = self._scan()          # change.kind, .start, .end, .text say what it was
        self.refresh()                     # the views paint the new marks

    def marks(self):
        return self.found

    def _scan(self) -> list[Mark]:
        return [Mark(Pos(number, hit.start()), Pos(number, hit.end()), "information", "Still to do", "todos")
                for number, line in enumerate(self.buffer.document.lines)
                for hit in TODO.finditer(line)]


class TodosPlugin(Plugin):
    def register(self) -> None:
        self.host.register_editor_extension("todos", Todos)
```

A mark is underlined in the text, the worst on a line is drawn beside its number while *Line numbers* is on, and its
message is the tooltip over it. `refresh()` may be called from any task: a language server's report arrives on one.
Rescanning the whole text on every key is fine for a demonstration. A real extension keeps its marks where they are
as `change` moves them, and does slow work on a task or a thread.

`saved(editor)` follows F2, `typed(editor, char)` follows a printable key, and `closed()` comes when the last view
leaves the text, when `wants` stops saying yes (call `editor.follow_extensions()` after your own switch changes), or
when Save as gives the text another name, after which a new instance is made for that name.

## Trying it headless

The same thing, run: Navigator on a fake terminal, an editor opened on a file, and the marks read back.

<!-- test -->
```python
from pathlib import Path

from navigator.__main__ import Navigator
from navigator.lib.config.file_history import open_editor
from navigator.lib.editor import extensions
from navigator.lib.editor.document import Pos
from navigator.lib.editor.extensions import EditorExtension, Mark
from navigator.testing import IDLE, FakeTerminal, Sandbox, Until, run_app


class Todos(EditorExtension):
    def marks(self):
        return [Mark(Pos(number, line.index("TODO")), Pos(number, line.index("TODO") + 4), "hint", "Still to do")
                for number, line in enumerate(self.buffer.document.lines) if "TODO" in line]


files = Path("texts").resolve()
files.mkdir()
(files / "notes.md").write_text("Done.\nTODO: the rest\n")


def editor(app):
    return getattr(app.shell.desktop.active_window, "editor", None)


extensions.register("todos", Todos)         # what the plugin host does, named by hand
try:
    with Sandbox(Path("home").resolve()):
        app = Navigator(files, files, terminal=FakeTerminal(80, 25))
        seen = {}
        run_app(app, [
            lambda a: a.shell.spawn(open_editor(a.shell.desktop, files / "notes.md")),
            IDLE,
            Until(lambda a: editor(a) is not None and editor(a).extension("todos") is not None),
            lambda a: seen.update(marks=editor(a).marks, said=editor(a).mark_text(editor(a).marks[0])),
        ])
finally:
    extensions.unregister("todos")

assert [(mark.start, mark.end) for mark in seen["marks"]] == [(Pos(1, 0), Pos(1, 4))]
assert seen["said"] == "2:1 Still to do"
```

## Commands the editor runs

`register_command` runs a command no widget handles, with the application as its target. A command about the text
under the cursor wants the editor instead: `register_widget_command` gives it to the class, and the handler gets the
editor the key or the menu was used in. Greying and ticking are per window, as for the editor's own commands.

```python
from dataclasses import dataclass

from navkit.commands import Command
from navkit.i18n import tr
from navigator.lib.editor.document import Pos
from navigator.plugin import Plugin
from navigator.widgets.editor.file_editor.file_editor import FileEditor


@dataclass(frozen=True, slots=True)
class NextTodo(Command):
    title = "Next TODO"


async def next_todo(editor, command) -> None:
    here = editor.position()
    marks = [mark for mark in editor.marks if mark.start > here] or list(editor.marks)
    if marks:
        editor.go_to(marks[0].start)
        editor.say(marks[0].message, tr("To do"))


def why_not(editor, command) -> str:
    editor.marks_seen                       # read, so a menu greys and ungreys as the marks change
    return "" if editor.marks else "Nothing to do"


class TodosPlugin(Plugin):
    def start(self, app) -> None:
        self.host.register_widget_command(FileEditor, NextTodo, next_todo, refusal=why_not)
        self.host.register_keys(FileEditor, {"ctrl+shift+t": NextTodo})
```

What the editor offers an extension is public and stays so: `position()`, `go_to()`, `selection()`,
`replace([(start, end, text)...])` (one undo step, the cursor carried along), `cursor_screen()` (where a
`PopupMenu` beside the cursor goes), `show_beside(text)` (the cursor's tooltip until it moves), `say()`, and
`await editor_for(path)` (the editor on another file, brought to the front or opened). The `lsp` plugin
(`plugins/lsp/navigator_plugin_lsp/`) uses all of them.

## A pane beside the text

A pane is a widget an editor window shows right of its text, a divider between them that the mouse drags. The window
shows one pane at a time and keeps the choice per file and on a saved desktop. Register how to make it and when it
cannot be shown; your own command shows it with `window.toggle_pane(name)`.

[`LayoutView`](../../reference/navigator/widgets/viewer/layout_view/layout_view.md) paints a rendered text in F3's
colours, and [`navigator.lib.viewer.markup`](../../reference/navigator/lib/viewer/markup.md) renders one as F3 does.
Together they make a pane that shows a text as F3 would, here an outline of a Markdown text's headings:

```python
from navkit.reactive import effect
from navml.background import Background
from navigator.lib.viewer import markup
from navigator.plugin import Plugin
from navigator.widgets.viewer.layout_view import LayoutView

_RENDER = Background("outline", workers=1)
#: What register_editor_pane("outline") answers in a plugin whose id is "outline".
PANE = "plugin_outline_outline"


def outline(lines: list[str], width: int):
    """On a thread: the headings, rendered as Markdown."""
    text = "\n".join(line for line in lines if line.startswith("#"))
    return markup.render("markdown", text.encode(), width)


class Outline(LayoutView):
    def __init__(self, window) -> None:
        super().__init__()
        self.window = window

    def mounted(self) -> None:
        super().mounted()
        effect(self, Outline._follow)

    def _follow(self) -> None:
        editor = self.window.editor
        _ = editor.revision                 # rendered again after every edit
        if self.window.pane != PANE or not self.width:
            return
        _RENDER.run(self, outline, list(editor.document.lines), self.width,
                    done=lambda outcome: setattr(self, "page", outcome.value))


class OutlinePlugin(Plugin):
    def register(self) -> None:
        self.host.register_editor_pane(
            "outline", Outline,
            refusal=lambda editor: "" if markup.format_for(editor.path) == "markdown" else "Markdown only")
```

The split preview does this for the whole text, waiting a moment after the last key, and scrolls with the text
(`LayoutView.show_offset`).

## An item on the option strip

The bottom frame's strip shows the editor's switches. `add_editor_option(make)` asks `make(editor)` for one more
when a window is made, a `navml.widgets.option_strip.OptionItem` with the command a click runs, or None for no
item. A command your plugin gave the editor (`register_widget_command`) ticks the item through its `checks`.

## The viewer

F3 takes new formats and new handlers through `register_markup_format` and `register_viewer` (see
[Writing a plugin](15-plugins.md) and [PLUGINS.md](../../../PLUGINS.md)). Anything else that should look like F3 uses
the same two pieces as the pane above: `markup.format_for(path)`, which picks the format by `[viewer]`'s masks and
the plugins' formats, `markup.render(format, data, width)`, run on a thread with `markup.limit_for(format)` as the
largest text, and a `LayoutView` to paint the `Layout`. `register_widget_command(FileViewer, ...)` gives the viewer
a command of its own, as it does the editor.
