<!-- source: 5b7e60cc24ee -->
# ListViewer

Senarai boleh skrol dengan kursor, di dalam bingkainya sendiri: `TListViewer` Turbo Vision. Ia melukis barisnya sendiri, maka sesuatu baris boleh berupa apa-apa nilai, tidak sekali-kali widget; bar skrol muncul pada bingkai kanan sebaik sahaja senarai lebih panjang daripada barisnya. [TreeView](tree-view.md), [FileList](file-list.md) dan [HistoryList](history-list.md) ialah senarai jenis ini.

![Senarai skema warna dalam kotak dialog, kursor pada "nord"](../../en/widgets/shots/list-viewer.svg)

## Dalam penanda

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

Dalam kotak dialog, senarai tidak mempunyai bingkainya sendiri (`framed: False`), seperti dalam DOS Navigator: bingkai kotak dialog sudah memadai, dan bar skrol mengambil lajur terakhir. `items` dan `cursor` diberi nilai awal, tidak sekali-kali diikat: senarai menggerakkan kursornya sendiri, dan sesuatu senarai perlu diganti, bukan diubah di tempatnya, untuk dikira berubah (`schemes.items = [*schemes.items, "ember"]`).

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

`selected` ialah item di bawah kursor (`schemes.selected == "nord"`), atau `None` dalam senarai kosong.

Apa yang dipaparkan oleh sesuatu baris, kapsyen bingkai dan maksud Enter ialah kaedah untuk di-override:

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

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `items` | `[]` | Apa yang disenaraikan. Diberi nilai awal, tidak sekali-kali diikat; gantikannya untuk mengubahnya. |
| `cursor` | `0` | Baris tempat kursor berada. Diberi nilai awal, tidak sekali-kali diikat. |
| `scroll` | `0` | Baris pertama yang ditunjukkan; ia mengikut kursor dengan sendirinya. |
| `header` | `0` | Baris yang dikekalkan di bawah bingkai atas, untuk tajuk lajur. |
| `framed` | `True` | Sama ada senarai melukis bingkainya sendiri; jika dimatikan, bar skrol mengambil lajur terakhir. |
| `tooltips` | `[]` | Satu petua alat bagi setiap item, mengikut susunan item. |
| `page_keys` | `True` | Sama ada PgUp dan PgDn menyelak senarai sehalaman; jika dimatikan, kekunci itu diteruskan ke luar (kepada paparan tab). |
| `error` | `None` | Mesej yang ditunjukkan di tempat baris-baris. |

Baris kursor hanya ditunjukkan selagi senarai memegang papan kekunci.

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Up, Down | Baris sebelumnya atau seterusnya |
| PgUp, PgDn | Satu halaman ke atas atau ke bawah |
| Home, End | Baris pertama atau terakhir |
| Enter | `choose()`: tiada apa-apa, sehingga subkelas menentukannya |

Klik menggerakkan kursor dan butang yang ditahan menyeretnya, menskrol melepasi tepi; klik dua kali ialah `choose()`; roda menskrol tiga baris.

## Lihat juga

- [`ListViewer` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
