<!-- source: 2c764be8188a -->
# TabStrip

Varaqlar qatori, har bir hujjatga bitta, har birida oʻz yopish belgisi: muharrir oynasi matni ustida koʻrsatadigan
narsa. [TabView](tab-view.md) dan farqli oʻlaroq, unga hech qanday sahifa tegishli emas. U sarlavhalarni saqlaydi va
sichqoncha nima soʻraganini hodisalar orqali aytadi; u turgan oyna oʻz hujjatlarini almashtiradi, yopadi va tartibini
oʻzgartiradi.

![Uchta varaqli qatori bor oyna, ikkinchisi saqlanmagan deb belgilangan](../../en/widgets/shots/tab-strip.svg)

## Belgilashda

`items` -- `TabItem` lardan iborat kortej, Python dan beriladi; belgilash tasmani joylashtiradi va uning hodisalariga
ishlov beradi.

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

## Python da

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

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `items` | `()` | Varaqlar, chapdan oʻngga, `TabItem` lar koʻrinishida. Uni oʻzgartirish uchun kortejni almashtiring. |
| `current` | `-1` | Joriy varaqning indeksi; hech biri boʻlmasa `-1`. |
| `first` | `0` | Koʻrinishdagi birinchi varaq, kengligiga sigʻmaydigan qator uchun. |

`TabItem` -- bu `caption`, `marked` (saqlanmagan: nomdan oldin `☼`) va `tooltip`.

Qismlar: `::tab` (joriysida `:selected`), `::close`, `::mark`, `::arrow`.

| Metod | Nima qiladi |
|---|---|
| `reveal(index)` | *index* varagʻi koʻrinadigan qilib aylantiradi |
| `scroll(delta)` | Qatorni *delta* varaq suradi |
| `tab_at(x)` | *x* ustuni ostidagi varaq |

## Hodisalar

| Hodisa | Qachon | Ishlovchi |
|---|---|---|
| `TabSelected(index)` | Varaq bosilganda | `on_tab_selected` |
| `TabClosing(index)` | Uning `×` belgisi bosilganda | `on_tab_closing` |
| `TabMoved(old, new)` | Ushlab turilgan varaq qoʻshnisining yarmidan oʻtkazib sudralganda | `on_tab_moved` |

Oʻng tugma bilan bosish *Yopish*, *Hammasini yopish* va *Boshqalarini yopish* menyusini ochadi, ular tasmadan
tashqariga qarab `CloseTab`, `CloseAllTabs` va `CloseOtherTabs` buyruqlarini (`navml.widgets.tab_strip.commands`)
soʻraydi: ularga oyna ishlov beradi. Gʻildirak va strelkalar kengligiga sigʻmaydigan qatorni aylantiradi.

## Shuningdek qarang

- [`TabStrip` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Hodisalar, buyruqlar va tugmalar](../05-events-commands-keys.md)
