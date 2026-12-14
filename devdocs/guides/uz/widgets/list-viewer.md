<!-- source: 5b7e60cc24ee -->
# ListViewer

Oʻz ramkasi ichidagi kursorli aylantiriladigan roʻyxat: Turbo Vision ning `TListViewer` i. U qatorlarini oʻzi
chizadi, shuning uchun qator har qanday qiymat boʻlishi mumkin, lekin hech qachon vidjet emas; roʻyxat qatorlar
sonidan uzunroq boʻlgach, oʻng ramkada aylantirish satri paydo boʻladi. [TreeView](tree-view.md),
[FileList](file-list.md) va [HistoryList](history-list.md) shu turdagi roʻyxatlardir.

![Muloqot oynasidagi rang sxemalari roʻyxati, kursor "nord" da](../../en/widgets/shots/list-viewer.svg)

## Belgilashda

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

Muloqot oynasida roʻyxat oʻz ramkasisiz boʻladi (`framed: False`), DOS Navigator dagi kabi: muloqot oynasining
ramkasi yetarli, aylantirish satri esa oxirgi ustunni egallaydi. `items` va `cursor` boshlangʻich qiymat bilan
beriladi, hech qachon bogʻlanmaydi: roʻyxat kursorni oʻzi siljitadi, roʻyxat esa oʻzgargan hisoblanishi uchun joyida
oʻzgartirilmaydi, balki almashtiriladi (`schemes.items = [*schemes.items, "ember"]`).

## Python da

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

`selected` -- kursor ostidagi element (`schemes.selected == "nord"`), boʻsh roʻyxatda esa `None`.

Qator nima deyishi, ramka sarlavhalari va Enter nimani anglatishi -- qayta belgilanadigan metodlar:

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

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `items` | `[]` | Roʻyxatlanadigan narsa. Boshlangʻich qiymat bilan beriladi, hech qachon bogʻlanmaydi; oʻzgartirish uchun uni almashtiring. |
| `cursor` | `0` | Kursor turgan qator. Boshlangʻich qiymat bilan beriladi, hech qachon bogʻlanmaydi. |
| `scroll` | `0` | Koʻrsatilgan birinchi qator; u kursorga oʻzi ergashadi. |
| `header` | `0` | Ustun sarlavhalari uchun yuqori ramka ostida ajratiladigan satrlar. |
| `framed` | `True` | Roʻyxat oʻz ramkasini chizadimi; oʻchiq boʻlsa, aylantirish satri oxirgi ustunni egallaydi. |
| `tooltips` | `[]` | Har bir element uchun maslahat, elementlar tartibida. |
| `page_keys` | `True` | PgUp va PgDn roʻyxatni sahifalab varaqlaydimi; oʻchiq boʻlsa, ular tashqariga (varaqlar koʻrinishiga) uzatiladi. |
| `error` | `None` | Qatorlar oʻrnida koʻrsatiladigan xabar. |

Kursor qatori faqat klaviatura roʻyxatda boʻlganda koʻrinadi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Up, Down | Oldingi yoki keyingi qator |
| PgUp, PgDn | Bir sahifa yuqoriga yoki pastga |
| Home, End | Birinchi yoki oxirgi qator |
| Enter | `choose()`: quyi sinf belgilamaguncha hech narsa qilmaydi |

Bosish kursorni siljitadi, bosib turilgan sichqoncha tugmasi esa uni sudraydi va chetlardan oʻtganda roʻyxatni
aylantiradi; ikki marta bosish -- `choose()`; gʻildirak uch qatorni aylantiradi.

## Shuningdek qarang

- [`ListViewer` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
