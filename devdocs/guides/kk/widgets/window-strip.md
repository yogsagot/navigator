<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md) терезелері бір жолда, нөмірлерімен, ең үстіңгісі белгіленген; біреуін шерту оны алдыға шығарады, ал тінтуір дөңгелегі олар бойынша қадамдайды. Navigator оны өз мәзір жолағының оң жақ шетіне қояды. Терезелер екіден аз болғанда ол ештеңе сызбайды, өйткені жалғыз терезе ешқашан көзден таса болмайды.

![Үш терезенің үстіндегі, оң жақ шетінде терезе жолағы бар мәзір жолағы](../../en/widgets/shots/window-strip.svg)

## Белгілеуде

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

Жолақ мәзір жолағынан кейін келеді, сонда ол оның үстінен сызылады.

## Python-да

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

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `desktop` | `None` | Терезелері тізілетін жұмыс үстелі. |
| `labels` | `False` | Чипте нөмірінен кейін терезенің `short_name()` атауы бола ма. |
| `align` | `"left"` | Чиптер өз енінің қай шетіне жанасады: `"left"` немесе `"right"`. |

Енге сыймайтын тым ұзын атаулар тек нөмірлерге дейін біркелкі қысқартылады; сонда да сыймағандары соңында `+3` түрінде саналады. Чиптің қалқымалы кеңесі -- оның терезесінің толық атауы және оны алдыға шығаратын перне.

Оның стильдер кестесіне арналған бөліктері: `WindowStrip::chip` және `WindowStrip::number`, әрқайсысында ең үстіңгі терезе үшін `:selected` бар.

## Оқиғалар мен пернелер

Ол пернелерді алмайды. Чипті шерту сол терезені белсенді етеді; жолақтың үстіндегі тінтуір дөңгелегі келесі немесе алдыңғы нөмірді алдыға шығарады, соңғысынан біріншісіне қарай айналып.

## Сондай-ақ қараңыз

- [`WindowStrip` кітапхана анықтамалығында](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Терезелер мен мәзірлер](../10-windows-and-menus.md)
