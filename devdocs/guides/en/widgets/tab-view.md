# TabView

Pages behind a row of tabs, one page shown at a time: a dialog that holds several groups of settings. Every child is a
page, and its tab is captioned with the page's `title`. A `TabPage` is the page that is nothing more: a titled
container whose controls keep the dialog's ids.

![A dialog with three tabs, its General page showing](shots/tab-view.svg)

## In markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

A page's first row is the tabs' baseline: lay its controls out from `y: 1` or lower, as in a dialog whose first row
is its frame. Every id is the dialog's whichever page it is on (`dialog.temp.value`).

## In Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Any widget can be a page: a component of its own with a `title` property works as well as a `TabPage`. Change pages
with `tabs.select(index)`, never by assigning `current`: `select` also hides the others and moves the keyboard.

## Properties

| Property | Default | What it is |
|---|---|---|
| `current` | `0` | The index of the page shown. Change it with `select()`. |
| `side` | `"top"` | `top`: boxed tabs over the page; `left`: a column of tabs beside it; `simple`: bare captions over a rule. |
| `tooltips` | `[]` | Each tab's tooltip, in step with the pages. |
| `joins_frame` | `False` | Whether the strip's ends lie on the parent's frame, meeting it in tees. |
| `TabPage.title` | `""` | The caption on the page's tab. |

Style properties: `border` (`single`) for the tabs and the baseline; parts `::tab`, `::selected`, `::arrow` and
`::current`.

| Method | What it does |
|---|---|
| `select(index)` | Show page *index* alone and give it the keyboard |
| `pages` | The pages, in tab order |
| `page_of(widget)` | The page a widget is on |

## Keys

| Key | What it does |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | The next or previous page, from anywhere on a page (also Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | The same, unless the control with the keyboard takes them |
| Left, Right, Home, End | With the keyboard on the strip: another tab |
| Tab | From the strip into the page, where the keyboard last was on it |

The strip comes last in the dialog's tab order, after its buttons. A click on a tab selects it; tabs that do not fit
scroll between `←` and `→`.

## See also

- [`TabView` in the reference](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` in the reference](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
