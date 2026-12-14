<!-- source: f217fd9d443a -->
# WindowStrip

Ferestrele unui [Desktop](desktop.md) pe o singură linie, după număr, cu cea de deasupra marcată; un clic pe una o aduce
în față, iar rotița mouse-ului trece de la una la alta. Navigator o pune la capătul din dreapta al barei de meniu. Nu
desenează nimic cât timp sunt mai puțin de două ferestre, deoarece una singură nu este niciodată ascunsă.

![O bară de meniu cu banda ferestrelor la capătul ei din dreapta, deasupra a trei ferestre](../../en/widgets/shots/window-strip.svg)

## În marcaj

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

Banda vine după bară, astfel încât se desenează peste ea.

## În Python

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

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `desktop` | `None` | Desktopul ale cărui ferestre sunt listate. |
| `labels` | `False` | Dacă o etichetă-cip (chip) poartă `short_name()` al ferestrei după numărul ei. |
| `align` | `"left"` | De care capăt al lățimii se țin cipurile: `"left"` sau `"right"`. |

Numele prea lungi pentru lățime sunt tăiate în mod egal, până la numerele singure; ce tot nu încape este numărat la
sfârșit ca `+3`. Indiciul unui cip este numele întreg al ferestrei lui și tasta care o aduce în față.

Părțile ei pentru o foaie de stil: `WindowStrip::chip` și `WindowStrip::number`, fiecare cu `:selected` pentru fereastra
de deasupra.

## Evenimente și taste

Nu primește taste. Un clic pe un cip activează fereastra lui; rotița deasupra benzii aduce în față numărul următor sau
precedent, trecând de la ultimul la primul.

## Vedeți și

- [`WindowStrip` în referința bibliotecii](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Ferestre și meniuri](../10-windows-and-menus.md)
