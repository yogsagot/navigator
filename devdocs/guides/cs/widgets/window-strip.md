<!-- source: f217fd9d443a -->
# WindowStrip

Okna [Desktop](desktop.md) na jednom řádku podle čísla, horní označené; kliknutí na některé ho přenese dopředu a
kolečko myši jimi prochází. Navigator ho umísťuje na pravý konec své lišty nabídek. Nic nevykresluje, dokud jsou
méně než dvě okna, protože jedno není nikdy mimo dohled.

![Lišta nabídek s pruhem oken na pravém konci, nad třemi okny](../../en/widgets/shots/window-strip.svg)

## Ve značkování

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

Pruh následuje po liště, aby se vykreslil přes ni.

## V Pythonu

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

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `desktop` | `None` | Plocha, jejíž okna se vypisují. |
| `labels` | `False` | Zda štítek (chip) nese za svým číslem `short_name()` okna. |
| `align` | `"left"` | Ke kterému konci své šířky se štítky drží: `"left"` nebo `"right"`. |

Jména příliš dlouhá pro šířku se zkracují rovnoměrně, až na samotná čísla; co se ani tak nevejde, se na konci
spočítá jako `+3`. Tip štítku je celé jméno jeho okna a klávesa, která ho přenese dopředu.

Jeho části pro šablonu stylů: `WindowStrip::chip` a `WindowStrip::number`, každá s `:selected` pro horní okno.

## Události a klávesy

Nepřijímá žádné klávesy. Kliknutí na štítek aktivuje to okno; kolečko myši nad pruhem přenese dopředu další nebo
předchozí číslo, dokola od posledního k prvnímu.

## Viz také

- [`WindowStrip` v referenční příručce knihovny](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Okna a nabídky](../10-windows-and-menus.md)
