<!-- source: f217fd9d443a -->
# WindowStrip

Okna [Desktop](desktop.md) w jednym wierszu, według numerów, z zaznaczonym górnym; kliknięcie jednego wysuwa je na
wierzch, a kółko myszy przechodzi przez nie po kolei. Navigator umieszcza go na prawym końcu swojego paska menu. Nie
rysuje niczego, dopóki okien jest mniej niż dwa, bo jedno nigdy nie jest poza zasięgiem wzroku.

![Pasek menu z paskiem okien na prawym końcu, nad trzema oknami](../../en/widgets/shots/window-strip.svg)

## W znacznikach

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

Pasek okien występuje po pasku menu, więc rysuje się na nim.

## W Pythonie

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

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `desktop` | `None` | Pulpit, którego okna są wyliczane. |
| `labels` | `False` | Czy etykietka (chip) niesie po swoim numerze `short_name()` okna. |
| `align` | `"left"` | Do którego końca swojej szerokości trzymają się etykietki: `"left"` lub `"right"`. |

Nazwy zbyt długie na szerokość są skracane równo, aż do samych numerów; to, co nadal się nie mieści, jest liczone na
końcu jako `+3`. Podpowiedź etykietki to pełna nazwa jej okna i klawisz, który wysuwa je na wierzch.

Jego części dla arkusza stylów: `WindowStrip::chip` i `WindowStrip::number`, każda z `:selected` dla górnego okna.

## Zdarzenia i klawisze

Nie przyjmuje klawiszy. Kliknięcie etykietki aktywuje to okno; kółko myszy nad paskiem wysuwa na wierzch następny lub
poprzedni numer, w kółko od ostatniego do pierwszego.

## Zobacz też

- [`WindowStrip` w dokumentacji biblioteki](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Okna i menu](../10-windows-and-menus.md)
