<!-- source: 5b7e60cc24ee -->
# ListViewer

Eine scrollende Liste mit Cursor in einem eigenen Rahmen: `TListViewer` von Turbo Vision. Sie zeichnet ihre Zeilen selbst, daher ist eine Zeile ein beliebiger Wert, nie ein Widget; eine Bildlaufleiste erscheint am rechten Rahmen, sobald die Liste länger ist als ihre Zeilen. [TreeView](tree-view.md), [FileList](file-list.md) und [HistoryList](history-list.md) sind Listen dieser Art.

![Eine Liste von Farbschemata in einem Dialog, der Cursor auf "nord"](../../en/widgets/shots/list-viewer.svg)

## In Markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

In einem Dialog kommt eine Liste ohne eigenen Rahmen aus (`framed: False`), wie bei DOS Navigator: Der Rahmen des Dialogs genügt, und die Bildlaufleiste nimmt die letzte Spalte ein. `items` und `cursor` werden vorbelegt, nie gebunden: Die Liste bewegt den Cursor selbst, und eine Liste wird ersetzt, nicht an Ort und Stelle verändert, damit sie als geändert gilt (`schemes.items = [*schemes.items, "ember"]`).

## In Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` ist der Eintrag unter dem Cursor (`schemes.selected == "nord"`), oder `None` in einer leeren Liste.

Was eine Zeile anzeigt, die Beschriftungen des Rahmens und was Enter bedeutet, sind Methoden zum Überschreiben:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `items` | `[]` | Was aufgelistet wird. Vorbelegt, nie gebunden; ersetzen Sie es, um es zu ändern. |
| `cursor` | `0` | Die Zeile, auf der der Cursor steht. Vorbelegt, nie gebunden. |
| `scroll` | `0` | Die erste angezeigte Zeile; sie folgt dem Cursor von selbst. |
| `header` | `0` | Zeilen, die unter dem oberen Rahmen freigehalten werden, für Spaltenüberschriften. |
| `framed` | `True` | Ob die Liste einen eigenen Rahmen zeichnet; ohne ihn nimmt die Bildlaufleiste die letzte Spalte ein. |
| `tooltips` | `[]` | Ein Tooltip pro Eintrag, in der Reihenfolge der Einträge. |
| `page_keys` | `True` | Ob PgUp und PgDn die Liste seitenweise blättern; ausgeschaltet gehen sie nach außen weiter (an eine Tab-Ansicht). |
| `error` | `None` | Eine Meldung, die anstelle der Zeilen angezeigt wird. |

Die Cursorzeile ist nur zu sehen, solange die Liste die Tastatur hat.

## Tasten

| Taste | Wirkung |
|---|---|
| Up, Down | Die vorige oder nächste Zeile |
| PgUp, PgDn | Eine Seite nach oben oder unten |
| Home, End | Die erste oder letzte Zeile |
| Enter | `choose()`: nichts, bis eine Unterklasse etwas festlegt |

Ein Klick bewegt den Cursor, und eine gehaltene Maustaste zieht ihn mit und scrollt über die Ränder hinaus; ein Doppelklick ist `choose()`; das Mausrad scrollt drei Zeilen.

## Siehe auch

- [`ListViewer` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
