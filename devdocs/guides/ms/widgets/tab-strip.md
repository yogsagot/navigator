<!-- source: 2c764be8188a -->
# TabStrip

Sebaris tab, satu bagi setiap dokumen, masing-masing dengan tanda tutupnya sendiri: apa yang dipaparkan oleh
tetingkap editor di atas teksnya. Tidak seperti [TabView](tab-view.md), ia tidak memiliki halaman. Ia memegang
kapsyen dan menyatakan apa yang diminta oleh tetikus sebagai peristiwa; tetingkap tempat ia berada yang menukar,
menutup dan menyusun semula dokumen-dokumennya.

![Tetingkap dengan sebaris tiga tab, yang kedua ditandakan belum disimpan](../../en/widgets/shots/tab-strip.svg)

## Dalam penanda

`items` ialah tuple `TabItem`, ditetapkan dari Python; penanda meletakkan jalur itu dan mengendalikan peristiwanya.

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

## Dalam Python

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

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `items` | `()` | Tab-tab, dari kiri ke kanan, sebagai `TabItem`. Gantikan tuple itu untuk mengubahnya. |
| `current` | `-1` | Indeks tab semasa; `-1` jika tiada. |
| `first` | `0` | Tab pertama yang kelihatan, untuk baris yang terlalu panjang bagi lebarnya. |

Sebuah `TabItem` ialah `caption`, `marked` (belum disimpan: `☼` sebelum nama) dan `tooltip`.

Bahagian: `::tab` (`:selected` pada tab semasa), `::close`, `::mark`, `::arrow`.

| Kaedah | Fungsinya |
|---|---|
| `reveal(index)` | Menatal supaya tab *index* kelihatan |
| `scroll(delta)` | Menggerakkan baris sebanyak *delta* tab |
| `tab_at(x)` | Tab di bawah lajur *x* |

## Peristiwa

| Peristiwa | Bila | Pengendali |
|---|---|---|
| `TabSelected(index)` | Sebuah tab ditekan | `on_tab_selected` |
| `TabClosing(index)` | `×` miliknya diklik | `on_tab_closing` |
| `TabMoved(old, new)` | Tab yang dipegang diseret melepasi separuh jirannya | `on_tab_moved` |

Klik kanan membuka menu *Tutup*, *Tutup semua* dan *Tutup yang lain*, yang meminta arahan `CloseTab`, `CloseAllTabs`
dan `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) dari jalur itu ke luar: tetingkap yang mengendalikannya.
Roda tetikus dan anak panah menatal baris yang terlalu panjang bagi lebarnya.

## Lihat juga

- [`TabStrip` dalam rujukan pustaka](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Peristiwa, arahan dan kekunci](../05-events-commands-keys.md)
