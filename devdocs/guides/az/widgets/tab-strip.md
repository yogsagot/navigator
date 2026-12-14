<!-- source: 2c764be8188a -->
# TabStrip

Tablar sırası, hər sənəd üçün bir tab, hər birinin öz bağlama işarəsi ilə: redaktor pəncərəsinin mətnin üstündə
göstərdiyi şey. [TabView](tab-view.md)-dan fərqli olaraq heç bir səhifəyə sahib deyil. O, başlıqları saxlayır və
siçanın nə istədiyini hadisələr kimi bildirir; sənədlərini isə içində durduğu pəncərə dəyişir, bağlayır və yenidən
sıralayır.

![Üç tab sırası olan pəncərə, ikincisi saxlanmamış kimi işarələnib](../../en/widgets/shots/tab-strip.svg)

## Nişanlamada

`items` Python-dan təyin olunan `TabItem`-lər kortejidir; nişanlama zolağı yerləşdirir və onun hadisələrini emal edir.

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

## Python-da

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

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `items` | `()` | Tablar, soldan sağa, `TabItem`-lər kimi. Dəyişmək üçün kortejin özünü əvəz edin. |
| `current` | `-1` | Cari tabın indeksi; heç biri üçün `-1`. |
| `first` | `0` | Görünən ilk tab, eninə sığmayacaq qədər uzun sıra üçün. |

`TabItem` `caption`, `marked` (saxlanmamış: addan əvvəl `☼`) və `tooltip`-dən ibarətdir.

Hissələr: `::tab` (cari tabda `:selected`), `::close`, `::mark`, `::arrow`.

| Metod | Nə edir |
|---|---|
| `reveal(index)` | *index* tabı görünəcək qədər sürüşdürür |
| `scroll(delta)` | Sıranı *delta* tab qədər irəli aparır |
| `tab_at(x)` | *x* sütununun altındakı tab |

## Hadisələr

| Hadisə | Nə vaxt | Emaledici |
|---|---|---|
| `TabSelected(index)` | Taba basılır | `on_tab_selected` |
| `TabClosing(index)` | Onun `×` işarəsinə klik edilir | `on_tab_closing` |
| `TabMoved(old, new)` | Saxlanılan tab qonşusunun yarısından o tərəfə sürüklənir | `on_tab_moved` |

Sağ klik *Bağla*, *Hamısını bağla* və *Digərlərini bağla* bəndlərindən ibarət menyu açır; onlar zolaqdan xaricə
doğru `CloseTab`, `CloseAllTabs` və `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) əmrlərini istəyir: onları
pəncərə emal edir. Təkər və oxlar enə sığmayan uzun sıranı sürüşdürür.

## Həmçinin baxın

- [`TabStrip` kitabxana arayışında](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Hadisələr, əmrlər və düymələr](../05-events-commands-keys.md)
