<!-- source: f217fd9d443a -->
# WindowStrip

Okná [Desktop](desktop.md) na jednom riadku, podľa čísla, s označeným vrchným; kliknutie na niektoré ho vynesie
dopredu a koliesko medzi nimi prechádza. Navigator ju umiestňuje na pravý koniec svojej lišty ponúk. Kým sú otvorené
menej ako dve okná, nič nevykresľuje, lebo jedno okno nie je nikdy skryté.

![Lišta ponúk s lištou okien na pravom konci, nad troma oknami](../../en/widgets/shots/window-strip.svg)

## V značkovaní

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

Lišta okien nasleduje po lište ponúk, aby sa vykreslila cez ňu.

## V Pythone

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

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `desktop` | `None` | Pracovná plocha, ktorej okná sa vypisujú. |
| `labels` | `False` | Či čip za svojím číslom nesie `short_name()` okna. |
| `align` | `"left"` | Ku ktorému koncu svojej šírky sa čipy držia: `"left"` alebo `"right"`. |

Názvy príliš dlhé pre danú šírku sa skracujú rovnomerne, až na samotné čísla; čo sa ani tak nezmestí, sa na konci
spočíta ako `+3`. Bublinová nápoveda čipu je celý názov jeho okna a kláves, ktorý ho vynesie dopredu.

Jej časti pre šablónu štýlov: `WindowStrip::chip` a `WindowStrip::number`, každá s `:selected` pre vrchné okno.

## Udalosti a klávesy

Neprijíma žiadne klávesy. Kliknutie na čip aktivuje dané okno; koliesko nad lištou vynesie dopredu ďalšie alebo
predchádzajúce číslo, dookola od posledného k prvému.

## Pozri tiež

- [`WindowStrip` v referenčnej príručke knižnice](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Okná a ponuky](../10-windows-and-menus.md)
