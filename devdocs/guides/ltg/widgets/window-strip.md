<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md) lūgi vīnā rindā, piec numera, viersejais izcalts; klikšķs iz kaida jū izceļ prīškā, a pelis ritenis īt caur jim. Navigator jū nūlik sovys izvieļnis joslys lobajā golā. Jei nikuo nazeimej, cikom lūgu ir mozuok nakai divi, deļtuo ka vīns lūgs nikod nav nūslāpts.

![Izvieļnis josla ar lūgu jūslu juos lobajā golā, viersā trejim lūgim](../../en/widgets/shots/window-strip.svg)

## Īzeimēšonā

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

Jūsla īt piec joslys, kab jei zeimātu viersā jai.

## Python kodā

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

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `desktop` | `None` | Dorbavērsma, kuras lūgi tiek uzskaiteiti. |
| `labels` | `False` | Voi čips aiz numera nas lūga `short_name()`. |
| `align` | `"left"` | Pi kura sova plotuma gola čipi turīs: `"left"` voi `"right"`. |

Vuordi, kas ir par garim plotumam, tiek leidzeigi saīsynuoti, da pat vīnim numerim; tū, kas vys vēļ naīsavītoj, saskaita golā kai `+3`. Čipa padūms ir juo lūga pylns vuords i tausteņs, kas jū izceļ prīškā.

Juos daļys stilu lopai: `WindowStrip::chip` i `WindowStrip::number`, kotra ar `:selected` viersejam lūgam.

## Nūtykumi i tausteni

Jei napajem nivīna taustena. Klikšķs iz čipa aktivizej itū lūgu; pelis ritenis viersā jūslai izceļ prīškā nuokamū voi īprīkšejū numeru, apleik nu pādejuo da pyrmuo.

## Verīs ari

- [`WindowStrip` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Lūgi i izvieļnis](../10-windows-and-menus.md)
