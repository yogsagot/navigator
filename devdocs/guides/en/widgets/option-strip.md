# OptionStrip

A row of a window's options, each a short label in brackets, lit while it is on and switched by a click, as the
editor's and viewer's are on their bottom frame: `═[↩]═[¶]═`. Each item is a command: whether it is lit is the
command's `checks` answer, whether it is greyed its `enables`, so the strip and the menus can never disagree.

![A window with an option strip on its bottom frame, Wrap lit and Hidden not](shots/option-strip.svg)

## In markup

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

The items are `OptionItem`s, whose labels are callables, so they are given from the hand-written half, after the
constructor: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## In Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

The strip paints only its items, nothing between them, so on a frame the frame's own line shows through. It takes the
colours of what it sits in; the library's sheet has no rule telling a lit item from the rest, so give it one where it
sits:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (the window's key) and a click on `[Wrap]` run the same command, and the strip lights from the same answer;
nothing has to tell it.

## Properties

| Property | Default | What it is |
|---|---|---|
| `items` | `()` | The `OptionItem`s, left to right. Replaced, never changed in place. |
| `target` | `None` | Whose options they are: the widget a click's command starts from, and whose `checks` and `enables` answer. |
| `room` | `0` | The columns there are; items that would pass it are left out, the last first. |
| `used_width` | computed | What the shown items take, for `width` to be bound to. |

An `OptionItem(command, label, lit=None, tooltip=None)`:

| Field | What it is |
|---|---|
| `command` | The command a click runs, a class or an instance. |
| `label` | A callable giving the text between the brackets; `""` leaves the item out for now. |
| `lit` | A callable overriding the command's `checks`: lit for a value rather than a switch. |
| `tooltip` | A callable giving what the item is; the key bound to its command is added after it. |

`option_label(word, (unicode, nerd), glyphs)` picks a symbol the terminal's glyph tier can draw, else the word. The
`::item` part takes the states `:checked` (on) and `:disabled` (its command cannot run).

## See also

- [`OptionStrip` in the reference](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), whose frame it usually sits on
- [Events, commands and keys](../05-events-commands-keys.md) for `checks` and `enables`
