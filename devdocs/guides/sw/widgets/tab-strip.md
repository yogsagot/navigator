<!-- source: 2c764be8188a -->
# TabStrip

Safu ya vichupo, kimoja kwa kila hati, kila kimoja na alama yake ya kufunga: kile ambacho dirisha la kihariri huonyesha juu ya maandishi yake. Tofauti na [TabView](tab-view.md) haimiliki kurasa. Hushikilia maelezo na husema kile kipanya kiliomba kama matukio; dirisha ambalo inakaa ndani yake hubadilisha, hufunga na kupanga upya hati zake.

![Dirisha lenye safu ya vichupo vitatu, cha pili kikiwa na alama ya kutohifadhiwa](../../en/widgets/shots/tab-strip.svg)

## Katika markup

`items` ni tuple ya `TabItem`, inayowekwa kutoka Python; markup huweka utepe na hushughulikia matukio yake.

```nml
from navml.widgets.tab_strip import TabStrip
from navml.widgets.window import Window

#: Several documents, a tab each.
DocumentsWindow(Window):
    title: "Documents"

    TabStrip:
        id: tabs
        x: 1
        y: 1
        height: 1
        anchors:
            right: 1
```

```python
# documents_window.py
from navml.widgets.tab_strip import TabClosing, TabItem, TabMoved, TabSelected
from navml.widgets.window import Window


class DocumentsWindow(Window):
    def show(self, names: list[str]) -> None:
        self.tabs.items = tuple(TabItem(name) for name in names)
        self.tabs.current = 0

    async def on_tabs_tab_selected(self, event: TabSelected) -> bool:
        self.tabs.current = event.index         # the strip only asks; the window decides
        return True

    async def on_tabs_tab_closing(self, event: TabClosing) -> bool:
        items = list(self.tabs.items)
        del items[event.index]
        self.tabs.items = tuple(items)          # a new tuple: a changed one would not count
        self.tabs.current = min(self.tabs.current, len(items) - 1)
        return True

    async def on_tabs_tab_moved(self, event: TabMoved) -> bool:
        items = list(self.tabs.items)
        items.insert(event.new, items.pop(event.old))
        self.tabs.items = tuple(items)
        self.tabs.current = event.new
        return True
```

## Katika Python

<!-- shot: 52x7 -->
```python
from navml.widgets.tab_strip import TabItem, TabStrip
from navml.widgets.window import Window


def example() -> Window:
    window = Window(x=1, y=0, width=50, height=6, title="Documents")
    strip = TabStrip(parent=window, x=1, y=1, width=48, height=1)
    strip.items = (
        TabItem("main.py"),
        TabItem("README.md", marked=True, tooltip="Not saved"),
        TabItem("setup.cfg"),
    )
    strip.current = 1
    return window
```

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `items` | `()` | Vichupo, kutoka kushoto kwenda kulia, kama `TabItem`. Badilisha tuple nzima ili kuibadilisha. |
| `current` | `-1` | Faharasa ya kichupo cha sasa; `-1` kwa hakuna. |
| `first` | `0` | Kichupo cha kwanza kinachoonekana, kwa safu ndefu kuliko upana wake. |

`TabItem` ni `caption`, `marked` (haijahifadhiwa: `☼` kabla ya jina) na `tooltip`.

Sehemu: `::tab` (`:selected` kwenye kile cha sasa), `::close`, `::mark`, `::arrow`.

| Mbinu | Hufanya nini |
|---|---|
| `reveal(index)` | Husogeza ili kichupo *index* kionekane |
| `scroll(delta)` | Husogeza safu vichupo *delta* |
| `tab_at(x)` | Kichupo kilicho chini ya safuwima *x* |

## Matukio

| Tukio | Lini | Kishughulikiaji |
|---|---|---|
| `TabSelected(index)` | Kichupo kinabonyezwa | `on_tab_selected` |
| `TabClosing(index)` | `×` yake inabofywa | `on_tab_closing` |
| `TabMoved(old, new)` | Kichupo kinachoshikiliwa kinaburutwa kupita nusu ya jirani | `on_tab_moved` |

Kubofya kulia hufungua menyu ya *Funga*, *Funga vyote* na *Funga vyote isipokuwa hiki*, ambazo huomba amri `CloseTab`, `CloseAllTabs` na `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) kutoka kwa utepe kuelekea nje: dirisha huzishughulikia. Gurudumu na mishale husogeza safu ndefu kuliko upana.

## Tazama pia

- [`TabStrip` katika marejeo ya maktaba](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Matukio, amri na vitufe](../05-events-commands-keys.md)
