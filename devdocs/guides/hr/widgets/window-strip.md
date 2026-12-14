<!-- source: f217fd9d443a -->
# WindowStrip

Prozori radne površine ([Desktop](desktop.md)) u jednom retku, po broju, s označenim gornjim; klik na jedan donosi ga naprijed, a
kotačić prolazi kroz njih. Navigator je stavlja na desni kraj svoje trake izbornika. Ne iscrtava ništa dok ima manje
od dva prozora, jer jedan nikad nije izvan pogleda.

![Traka izbornika s trakom prozora na desnom kraju, iznad triju prozora](../../en/widgets/shots/window-strip.svg)

## U označavanju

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

Traka prozora dolazi nakon trake izbornika kako bi se iscrtala preko nje.

## U Pythonu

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

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `desktop` | `None` | Radna površina čiji se prozori navode. |
| `labels` | `False` | Nosi li značka (chip) nakon svog broja `short_name()` prozora. |
| `align` | `"left"` | Kojeg se kraja svoje širine značke drže: `"left"` ili `"right"`. |

Imena preduga za širinu skraćuju se ravnomjerno, sve do samih brojeva; ono što ni tada ne stane broji se na kraju kao
`+3`. Savjet značke je puno ime njezina prozora i tipka koja ga donosi naprijed.

Njezini dijelovi za stilsku tablicu: `WindowStrip::chip` i `WindowStrip::number`, svaki s `:selected` za gornji
prozor.

## Događaji i tipke

Ne prima tipke. Klik na značku aktivira taj prozor; kotačić iznad trake donosi naprijed sljedeći ili prethodni broj,
ukrug od posljednjeg do prvog.

## Vidi također

- [`WindowStrip` u referentnom priručniku knjižnice](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Prozori i izbornici](../10-windows-and-menus.md)
