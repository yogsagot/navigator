<!-- source: 2c764be8188a -->
# TabStrip

Fitxa-errenkada bat, fitxa bat dokumentu bakoitzeko, bakoitza bere ixteko markarekin: editore-leiho batek bere
testuaren gainean erakusten duena. [TabView](tab-view.md) batek ez bezala, ez du orririk. Etiketak gordetzen ditu eta
saguak eskatutakoa gertaera gisa adierazten du; barruan dagoen leihoak aldatzen, ixten eta berrantolatzen ditu bere
dokumentuak.

![Hiru fitxako errenkada bat duen leihoa, bigarrena gorde gabe gisa markatuta](../../en/widgets/shots/tab-strip.svg)

## Markaketan

`items` `TabItem` elementuen tupla bat da, Pythonetik ezarria; markaketak fitxa-errenkada kokatzen du eta haren
gertaerak kudeatzen ditu.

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

## Pythonen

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

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `items` | `()` | Fitxak, ezkerretik eskuinera, `TabItem` gisa. Ordezkatu tupla aldatzeko. |
| `current` | `-1` | Uneko fitxaren indizea; `-1` bat ere ez badago. |
| `first` | `0` | Ikusgai dagoen lehen fitxa, bere zabalerarako luzeegia den errenkada baterako. |

`TabItem` bat `caption`, `marked` (gorde gabe: `☼` bat izenaren aurretik) eta `tooltip` da.

Zatiak: `::tab` (`:selected` unekoan), `::close`, `::mark`, `::arrow`.

| Metodoa | Zer egiten duen |
|---|---|
| `reveal(index)` | Korritzen du *index* fitxa ikusgai egon dadin |
| `scroll(delta)` | Errenkada *delta* fitxa mugitzen du |
| `tab_at(x)` | *x* zutabearen azpiko fitxa |

## Gertaerak

| Gertaera | Noiz | Kudeatzailea |
|---|---|---|
| `TabSelected(index)` | Fitxa bat sakatzen denean | `on_tab_selected` |
| `TabClosing(index)` | Haren `×` ikurrean klik egiten denean | `on_tab_closing` |
| `TabMoved(old, new)` | Eutsitako fitxa bat auzokide baten erdia baino haratago arrastatzen denean | `on_tab_moved` |

Eskuineko klik batek *Itxi*, *Itxi guztiak* eta *Itxi besteak* sarrerak dituen menu bat irekitzen du, eta horiek
`CloseTab`, `CloseAllTabs` eta `CloseOtherTabs` komandoak (`navml.widgets.tab_strip.commands`) eskatzen dituzte
fitxa-errenkadatik kanpora: leihoak kudeatzen ditu. Sagu-gurpilak eta geziek zabalerarako luzeegia den errenkada bat
korritzen dute.

## Ikusi hauek ere

- [`TabStrip` liburutegiaren erreferentzian](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Gertaerak, komandoak eta teklak](../05-events-commands-keys.md)
