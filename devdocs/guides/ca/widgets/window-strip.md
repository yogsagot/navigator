<!-- source: f217fd9d443a -->
# WindowStrip

Les finestres d'un [Desktop](desktop.md) en una sola línia, per número, amb la de dalt marcada; un clic sobre una la
porta al davant i la roda del ratolí les recorre. Navigator la posa a l'extrem dret de la seva barra de menús. No pinta
res mentre hi ha menys de dues finestres, ja que una sola no queda mai amagada.

![Una barra de menús amb la franja de finestres a l'extrem dret, sobre tres finestres](../../en/widgets/shots/window-strip.svg)

## En marcatge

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

La franja va després de la barra perquè es pinti per sobre.

## En Python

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

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `desktop` | `None` | L'escriptori les finestres del qual es llisten. |
| `labels` | `False` | Si un xip porta el `short_name()` de la finestra després del número. |
| `align` | `"left"` | A quin extrem de la seva amplada s'arrengleren els xips: `"left"` o `"right"`. |

Els noms massa llargs per a l'amplada es retallen per igual, fins a quedar només els números; el que encara no hi cap
es compta al final com a `+3`. La indicació emergent d'un xip és el nom complet de la seva finestra i la tecla que la
porta al davant.

Les seves parts per a un full d'estils: `WindowStrip::chip` i `WindowStrip::number`, cadascuna amb `:selected` per a
la finestra de dalt.

## Esdeveniments i tecles

No pren cap tecla. Un clic sobre un xip activa aquella finestra; la roda del ratolí sobre la franja porta al davant el
número següent o l'anterior, tornant del darrer al primer.

## Vegeu també

- [`WindowStrip` a la referència de la biblioteca](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Finestres i menús](../10-windows-and-menus.md)
