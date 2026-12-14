<!-- source: 3fe14bd186e9 -->
# TabView

Seiten hinter einer Reihe von Reitern, eine Seite zur Zeit sichtbar: ein Dialog, der mehrere Gruppen von Einstellungen enthält. Jedes Kind ist eine Seite, und ihr Reiter trägt den `title` der Seite als Beschriftung. Eine `TabPage` ist die Seite, die nichts weiter ist: ein Container mit Titel, dessen Steuerelemente die Ids des Dialogs behalten.

![Ein Dialog mit drei Reitern, seine Seite General sichtbar](../../en/widgets/shots/tab-view.svg)

## In Markup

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

Die erste Zeile einer Seite ist die Grundlinie der Reiter: Legen Sie ihre Steuerelemente ab `y: 1` oder tiefer an, wie in einem Dialog, dessen erste Zeile sein Rahmen ist. Jede Id gehört dem Dialog, auf welcher Seite sie auch steht (`dialog.temp.value`).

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

Jedes Widget kann eine Seite sein: Eine eigene Komponente mit einer Eigenschaft `title` funktioniert ebenso gut wie eine `TabPage`. Wechseln Sie Seiten mit `tabs.select(index)`, nie durch Zuweisen von `current`: `select` verbirgt auch die anderen und bewegt die Tastatur.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `current` | `0` | Der Index der angezeigten Seite. Ändern Sie ihn mit `select()`. |
| `side` | `"top"` | `top`: umrahmte Reiter über der Seite; `left`: eine Spalte von Reitern daneben; `simple`: bloße Beschriftungen über einer Linie. |
| `tooltips` | `[]` | Der Tooltip jedes Reiters, parallel zu den Seiten. |
| `joins_frame` | `False` | Ob die Enden der Leiste auf dem Rahmen des Elternelements liegen und ihn in T-Stücken treffen. |
| `TabPage.title` | `""` | Die Beschriftung auf dem Reiter der Seite. |

Stileigenschaften: `border` (`single`) für die Reiter und die Grundlinie; Teile `::tab`, `::selected`, `::arrow` und `::current`.

| Methode | Wirkung |
|---|---|
| `select(index)` | Seite *index* allein anzeigen und ihr die Tastatur geben |
| `pages` | Die Seiten, in Reiterreihenfolge |
| `page_of(widget)` | Die Seite, auf der ein Widget steht |

## Tasten

| Taste | Wirkung |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Die nächste oder vorige Seite, von überall auf einer Seite (auch Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Dasselbe, sofern das Steuerelement mit der Tastatur sie nicht selbst nimmt |
| Left, Right, Home, End | Mit der Tastatur auf der Leiste: ein anderer Reiter |
| Tab | Von der Leiste in die Seite, dorthin, wo die Tastatur zuletzt auf ihr war |

Die Leiste steht in der Tab-Reihenfolge des Dialogs an letzter Stelle, nach seinen Schaltflächen. Ein Klick auf einen Reiter wählt ihn; Reiter, die nicht passen, scrollen zwischen `←` und `→`.

## Siehe auch

- [`TabView` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
