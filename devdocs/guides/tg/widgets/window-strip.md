<!-- source: f217fd9d443a -->
# WindowStrip

Тирезаҳои [Desktop](desktop.md) дар як сатр, аз рӯи рақам, тирезаи болоӣ нишондор; зер кардан ба яке онро ба пеш
мебарорад ва чархаки муш аз байни онҳо қадам ба қадам мегузарад. Navigator онро дар охири рости навори менюи худ
мегузорад. То вақте ки камтар аз ду тиреза ҳаст, он ҳеҷ чиз намекашад, зеро як тиреза ҳеҷ гоҳ аз назар пинҳон
намешавад.

![Навори меню бо навори тирезаҳо дар охири росташ, бар болои се тиреза](../../en/widgets/shots/window-strip.svg)

## Дар нишонагузорӣ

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

Навори тирезаҳо пас аз навори меню меояд, то болои он кашида шавад.

## Дар Python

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

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `desktop` | `None` | Мизи корие, ки тирезаҳояш номбар карда мешаванд. |
| `labels` | `False` | Оё чип пас аз рақамаш `short_name()`-и тирезаро дорад. |
| `align` | `"left"` | Чипҳо ба кадом охири паҳнои он часпида меистанд: `"left"` ё `"right"`. |

Номҳое, ки барои паҳно дарозанд, баробар бурида мешаванд, то танҳо рақамҳо бимонанд; он чи боз ҷой намегирад, дар
охир ҳамчун `+3` шумурда мешавад. Маслиҳати чип номи пурраи тирезаи он ва тугмаест, ки онро ба пеш мебарорад.

Қисмҳои он барои ҷадвали услубҳо: `WindowStrip::chip` ва `WindowStrip::number`, ҳар кадом бо `:selected` барои
тирезаи болоӣ.

## Ҳодисаҳо ва тугмаҳо

Он ягон тугма намегирад. Зер кардан ба чип ҳамон тирезаро фаъол мекунад; чархаки муш бар болои навор рақами
навбатӣ ё қаблиро ба пеш мебарорад, аз охирин боз ба аввалин.

## Инчунин нигаред

- [`WindowStrip` дар маълумотномаи китобхона](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Тирезаҳо ва менюҳо](../10-windows-and-menus.md)
