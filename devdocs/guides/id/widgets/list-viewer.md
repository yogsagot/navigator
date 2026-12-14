<!-- source: 5b7e60cc24ee -->
# ListViewer

Daftar bergulir dengan kursor, di dalam bingkainya sendiri: `TListViewer` milik Turbo Vision. Ia menggambar
baris-barisnya sendiri, jadi sebuah baris adalah nilai apa pun, tidak pernah widget; bilah gulir muncul pada bingkai
kanan begitu daftar lebih panjang daripada barisnya. [TreeView](tree-view.md), [FileList](file-list.md) dan
[HistoryList](history-list.md) adalah daftar jenis ini.

![Daftar skema warna dalam kotak dialog, kursor pada "nord"](../../en/widgets/shots/list-viewer.svg)

## Dalam markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

Di dalam kotak dialog, daftar tidak memakai bingkainya sendiri (`framed: False`), seperti di DOS Navigator: bingkai
kotak dialog sudah cukup, dan bilah gulir mengambil kolom terakhir. `items` dan `cursor` diberi nilai awal, tidak
pernah diikat: daftar memindahkan kursor sendiri, dan sebuah list diganti, bukan diubah di tempat, agar terhitung
berubah (`schemes.items = [*schemes.items, "ember"]`).

## Dalam Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` adalah item di bawah kursor (`schemes.selected == "nord"`), atau `None` dalam daftar kosong.

Isi sebuah baris, keterangan pada bingkai, dan arti Enter adalah metode yang dapat ditimpa (override):

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `items` | `[]` | Apa yang didaftar. Diberi nilai awal, tidak pernah diikat; ganti untuk mengubahnya. |
| `cursor` | `0` | Baris tempat kursor berada. Diberi nilai awal, tidak pernah diikat. |
| `scroll` | `0` | Baris pertama yang ditampilkan; ia mengikuti kursor dengan sendirinya. |
| `header` | `0` | Baris yang disisihkan di bawah bingkai atas, untuk judul kolom. |
| `framed` | `True` | Apakah daftar menggambar bingkainya sendiri; jika mati, bilah gulir mengambil kolom terakhir. |
| `tooltips` | `[]` | Satu tooltip per item, dalam urutan item. |
| `page_keys` | `True` | Apakah PgUp dan PgDn menggulir daftar per halaman; jika mati, keduanya diteruskan ke luar (ke tab view). |
| `error` | `None` | Pesan yang ditampilkan sebagai ganti baris-baris. |

Baris kursor hanya tampak selama daftar memegang keyboard.

## Tombol

| Tombol | Fungsinya |
|---|---|
| Up, Down | Baris sebelumnya atau berikutnya |
| PgUp, PgDn | Satu halaman ke atas atau ke bawah |
| Home, End | Baris pertama atau terakhir |
| Enter | `choose()`: tidak melakukan apa pun, sampai subkelas menentukannya |

Klik memindahkan kursor dan tombol mouse yang ditahan menyeretnya, menggulir melewati tepi; klik ganda adalah
`choose()`; roda mouse menggulir tiga baris.

## Lihat juga

- [`ListViewer` di referensi pustaka](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
