<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md) langai vienoje eilutėje, pagal numerius, viršutinis pažymėtas; spustelėjus vieną, jis iškeliamas
į priekį, o ratukas pereina per juos iš eilės. Navigator ją deda dešiniajame savo meniu juostos gale. Kol langų yra
mažiau nei du, ji nieko nepiešia, nes vienas langas niekada nebūna paslėptas.

![Meniu juosta su langų juosta dešiniajame jos gale, virš trijų langų](../../en/widgets/shots/window-strip.svg)

## Žymėjime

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

Langų juosta aprašoma po meniu juostos, kad būtų piešiama virš jos.

## Python kalba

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

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `desktop` | `None` | Darbalaukis, kurio langai išvardijami. |
| `labels` | `False` | Ar žetone po numerio rodomas lango `short_name()`. |
| `align` | `"left"` | Prie kurio pločio galo laikosi žetonai: `"left"` arba `"right"`. |

Per ilgi pločiui pavadinimai trumpinami tolygiai, iki vien numerių; tai, kas vis tiek netelpa, suskaičiuojama gale
kaip `+3`. Žetono patarimas yra visas jo lango pavadinimas ir klavišas, kuris jį iškelia į priekį.

Jos dalys stilių lapui: `WindowStrip::chip` ir `WindowStrip::number`, kiekviena su `:selected` viršutiniam langui.

## Įvykiai ir klavišai

Ji klavišų nepriima. Spustelėjus žetoną, suaktyvinamas tas langas; ratukas virš juostos iškelia į priekį kitą arba
ankstesnį numerį, ratu nuo paskutinio iki pirmojo.

## Taip pat žr.

- [`WindowStrip` bibliotekos žinyne](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Langai ir meniu](../10-windows-and-menus.md)
