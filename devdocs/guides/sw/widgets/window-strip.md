<!-- source: f217fd9d443a -->
# WindowStrip

Madirisha ya [Desktop](desktop.md) kwenye mstari mmoja, kwa nambari, la juu likiwa limewekewa alama; kubofya moja hulileta mbele na gurudumu hupitia kati yao. Navigator huuweka kwenye mwisho wa kulia wa upau wake wa menyu. Hauchori chochote wakati kuna madirisha machache kuliko mawili, kwa kuwa dirisha moja kamwe halifichiki.

![Upau wa menyu wenye utepe wa madirisha kwenye mwisho wake wa kulia, juu ya madirisha matatu](../../en/widgets/shots/window-strip.svg)

## Katika markup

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

Utepe huja baada ya upau ili uchore juu yake.

## Katika Python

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

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `desktop` | `None` | Eneo-kazi ambalo madirisha yake yanaorodheshwa. |
| `labels` | `False` | Kama chipu (chip) hubeba `short_name()` ya dirisha baada ya nambari yake. |
| `align` | `"left"` | Chipu hushikamana na mwisho upi wa upana wake: `"left"` au `"right"`. |

Majina marefu mno kwa upana hukatwa kwa usawa, hadi kubaki nambari pekee; kisichotosha bado huhesabiwa mwishoni kama `+3`. Kidokezo cha chipu ni jina zima la dirisha lake na kitufe kinacholileta mbele.

Sehemu zake kwa laha ya mitindo: `WindowStrip::chip` na `WindowStrip::number`, kila moja ikiwa na `:selected` kwa dirisha la juu.

## Matukio na vitufe

Haupokei vitufe vyovyote. Kubofya chipu huamilisha dirisha hilo; gurudumu juu ya utepe huleta mbele nambari inayofuata au iliyotangulia, likizunguka kutoka la mwisho hadi la kwanza.

## Tazama pia

- [`WindowStrip` katika marejeo ya maktaba](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Madirisha na menyu](../10-windows-and-menus.md)
