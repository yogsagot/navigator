<!-- source: ca7062c22550 -->
# MenuBox

Ein geöffnetes Menü: eine gerahmte Spalte von Einträgen, von denen einer ausgewählt ist, gezeichnet so, wie `TMenuBox.Draw` von Turbo Vision es zeichnet. Eine [MenuBar](menu-bar.md) klappt eines unter ihrer Beschriftung auf, und ein [PopupMenu](popup-menu.md) öffnet eines an beliebiger Stelle; eine `MenuBox` ist das, was sie zeichnen, und nimmt selbst keine Tasten entgegen.

![Ein Menüfeld mit dem Titel "Edit", der zweite Eintrag ausgewählt und einer ausgegraut](../../en/widgets/shots/menu-box.svg)

Eine Anwendung erzeugt selten selbst ein Feld: Sie schreibt das [SubMenu](menu-bar.md#submenu-menuitem-und-menuline) und lässt eine Leiste oder ein Popup es öffnen. Erzeugen Sie eines direkt, um ein Menü zu zeichnen, das die Tastatur nicht annimmt, etwa eine Vorschau.

## In Markup

Was ein Feld zeigt, sind die Einträge eines `SubMenu`; das Feld selbst erzeugt, wer es öffnet:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## In Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` ist die Größe `(width, height)`, die ein Feld für *menu* einnimmt: der breiteste Eintrag plus sechs, seine Taste und zwei Leerzeichen, nie unter zehn; eine Zeile pro Eintrag und zwei für den Rahmen. Ein Feld, das kleiner geöffnet wird, scrollt, mit `▲` und `▼` auf seinem Rahmen, wo Einträge verborgen sind.

## Eigenschaften

| Name | Standard | Bedeutung |
|---|---|---|
| `menu` | `None` | Das angezeigte `SubMenu`; das erste Argument des Konstruktors. |
| `current` | `-1` | Der ausgewählte Eintrag, ein Index in `entries()`; -1 für keinen. |
| `title` | `""` | Eine im oberen Rahmen zentrierte Beschriftung; das Feld wird breiter, um sie aufzunehmen. |
| `footer` | `""` | Eine im unteren Rahmen zentrierte Beschriftung. |
| `behind` | `None` | Das Widget, aus dessen Sicht entschieden wird, welche Einträge aktiviert sind. |
| `shadow` | `True` | Es wirft den Schatten von Turbo Vision. |

Ein Eintrag ist ausgegraut, wenn er `disabled` ist oder nichts seinen Befehl von `behind` aus ausführen kann; ein eingeschalteter Umschalter trägt ein Häkchen `√`. Seine Teile für ein Stylesheet: `MenuBox::item` und `MenuBox::hotkey`, jeweils mit `:selected` und `:disabled`.

## Tasten

Keine: Die Leiste oder das Popup, das es geöffnet hat, bewegt `current` und wählt. Mit `step(delta)`, `move(delta)` und `page(delta)` bewegen sie es, wobei Trennlinien übersprungen werden.

## Siehe auch

- [`MenuBox` in der Bibliotheksreferenz](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Fenster und Menüs](../10-windows-and-menus.md)
