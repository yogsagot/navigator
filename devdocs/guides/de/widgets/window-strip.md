<!-- source: f217fd9d443a -->
# WindowStrip

Die Fenster eines [Desktop](desktop.md) in einer Zeile, nach Nummer, das oberste markiert; ein Klick auf eines holt
es nach vorn, und das Mausrad blättert durch sie. Navigator setzt sie an das rechte Ende seiner Menüleiste. Sie
zeichnet nichts, solange es weniger als zwei Fenster gibt, denn ein einzelnes ist nie verdeckt.

![Eine Menüleiste mit der Fensterleiste an ihrem rechten Ende, über drei Fenstern](../../en/widgets/shots/window-strip.svg)

## In Markup

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

Die Leiste kommt nach der Menüleiste, damit sie über ihr gezeichnet wird.

## In Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `desktop` | `None` | Der Desktop, dessen Fenster aufgelistet werden. |
| `labels` | `False` | Ob ein Chip nach seiner Nummer den `short_name()` des Fensters trägt. |
| `align` | `"left"` | An welches Ende ihrer Breite sich die Chips halten: `"left"` oder `"right"`. |

Namen, die für die Breite zu lang sind, werden gleichmäßig gekürzt, bis hinunter zu den bloßen Nummern; was dann noch
nicht passt, wird am Ende als `+3` gezählt. Der Tooltip eines Chips ist der vollständige Name seines Fensters und die
Taste, die es nach vorn holt.

Ihre Teile für ein Stylesheet: `WindowStrip::chip` und `WindowStrip::number`, jeweils mit `:selected` für das oberste
Fenster.

## Ereignisse und Tasten

Sie nimmt keine Tasten. Ein Klick auf einen Chip aktiviert dieses Fenster; das Mausrad über der Leiste holt die
nächste oder vorige Nummer nach vorn, vom letzten Fenster wieder zum ersten.

## Siehe auch

- [`WindowStrip` in der Bibliotheksreferenz](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Fenster und Menüs](../10-windows-and-menus.md)
