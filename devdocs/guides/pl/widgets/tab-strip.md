<!-- source: 2c764be8188a -->
# TabStrip

Rząd kart, po jednej na dokument, każda z własnym znakiem zamknięcia: to, co okno edytora pokazuje nad tekstem. W
odróżnieniu od [TabView](tab-view.md) nie posiada stron. Trzyma podpisy i zgłasza zdarzeniami, o co prosiła mysz;
okno, w którym siedzi, przełącza, zamyka i przestawia swoje dokumenty.

![Okno z rzędem trzech kart, druga oznaczona jako niezapisana](../../en/widgets/shots/tab-strip.svg)

## W znacznikach

`items` to krotka elementów `TabItem`, ustawiana z Pythona; znaczniki umieszczają pasek i obsługują jego zdarzenia.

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

## W Pythonie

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

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `items` | `()` | Karty, od lewej do prawej, jako elementy `TabItem`. Żeby to zmienić, zastępuje się krotkę. |
| `current` | `-1` | Indeks bieżącej karty; `-1`, gdy żadnej. |
| `first` | `0` | Pierwsza widoczna karta, dla rzędu zbyt długiego na swoją szerokość. |

`TabItem` to `caption`, `marked` (niezapisana: `☼` przed nazwą) i `tooltip`.

Części: `::tab` (`:selected` na bieżącej), `::close`, `::mark`, `::arrow`.

| Metoda | Co robi |
|---|---|
| `reveal(index)` | Przewija tak, by karta *index* była widoczna |
| `scroll(delta)` | Przesuwa rząd o *delta* kart |
| `tab_at(x)` | Karta pod kolumną *x* |

## Zdarzenia

| Zdarzenie | Kiedy | Procedura obsługi |
|---|---|---|
| `TabSelected(index)` | Karta zostaje naciśnięta | `on_tab_selected` |
| `TabClosing(index)` | Kliknięto jej `×` | `on_tab_closing` |
| `TabMoved(old, new)` | Przytrzymaną kartę przeciągnięto za połowę sąsiadki | `on_tab_moved` |

Kliknięcie prawym przyciskiem otwiera menu z pozycjami *Zamknij*, *Zamknij wszystkie* i *Zamknij pozostałe*, które
proszą o polecenia `CloseTab`, `CloseAllTabs` i `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) od paska na
zewnątrz: obsługuje je okno. Kółko myszy i strzałki przewijają rząd zbyt długi na szerokość.

## Zobacz też

- [`TabStrip` w dokumentacji biblioteki](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Zdarzenia, polecenia i klawisze](../05-events-commands-keys.md)
