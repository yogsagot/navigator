<!-- source: 2c764be8188a -->
# TabStrip

Sebaris tab, satu untuk setiap dokumen, masing-masing dengan tanda tutupnya sendiri: yang ditampilkan jendela editor
di atas teksnya. Berbeda dengan [TabView](tab-view.md), ia tidak memiliki halaman. Ia memuat keterangan dan
menyampaikan apa yang diminta mouse sebagai peristiwa; jendela tempatnya berada yang berpindah antara, menutup dan
mengurutkan ulang dokumen-dokumennya.

![Jendela dengan sebaris tiga tab, yang kedua ditandai belum disimpan](../../en/widgets/shots/tab-strip.svg)

## Dalam markup

`items` adalah tuple berisi `TabItem`, ditetapkan dari Python; markup menempatkan strip dan menangani
peristiwa-peristiwanya.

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

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `items` | `()` | Tab-tabnya, dari kiri ke kanan, sebagai `TabItem`. Gantilah tuple-nya untuk mengubahnya. |
| `current` | `-1` | Indeks tab saat ini; `-1` bila tidak ada. |
| `first` | `0` | Tab pertama yang terlihat, untuk baris yang terlalu panjang bagi lebarnya. |

Sebuah `TabItem` terdiri atas `caption`, `marked` (belum disimpan: `☼` sebelum nama) dan `tooltip`.

Bagian: `::tab` (`:selected` pada tab saat ini), `::close`, `::mark`, `::arrow`.

| Metode | Fungsinya |
|---|---|
| `reveal(index)` | Menggulir sehingga tab *index* terlihat |
| `scroll(delta)` | Menggeser baris sejauh *delta* tab |
| `tab_at(x)` | Tab di bawah kolom *x* |

## Peristiwa

| Peristiwa | Kapan | Handler |
|---|---|---|
| `TabSelected(index)` | Sebuah tab ditekan | `on_tab_selected` |
| `TabClosing(index)` | `×`-nya diklik | `on_tab_closing` |
| `TabMoved(old, new)` | Tab yang ditahan diseret melewati setengah tetangganya | `on_tab_moved` |

Klik kanan membuka menu berisi *Tutup*, *Tutup semua* dan *Tutup lainnya*, yang meminta perintah `CloseTab`,
`CloseAllTabs` dan `CloseOtherTabs` (`navml.widgets.tab_strip.commands`) dari strip ke arah luar: jendela yang
menanganinya. Roda mouse dan panah menggulir baris yang terlalu panjang bagi lebarnya.

## Lihat juga

- [`TabStrip` di referensi pustaka](../../../reference/navml/widgets/tab_strip/tab_strip.md#tabstrip)
- [TabView](tab-view.md), [WindowStrip](window-strip.md), [Window](window.md)
- [Peristiwa, perintah dan tombol](../05-events-commands-keys.md)
