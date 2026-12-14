<!-- source: 5b7e60cc24ee -->
# ListViewer

Kendi çerçevesi içinde, imleci olan kaydırılabilir bir liste: Turbo Vision'ın `TListViewer`'ı. Satırlarını kendisi
çizer, bu yüzden bir satır herhangi bir değerdir, asla bir widget değildir; liste satırlarından uzun olunca sağ
çerçevede bir kaydırma çubuğu belirir. [TreeView](tree-view.md), [FileList](file-list.md) ve
[HistoryList](history-list.md) bu türden listelerdir.

![Bir iletişim kutusunda, imleci "nord" üzerinde olan bir renk şemaları listesi](../../en/widgets/shots/list-viewer.svg)

## İşaretleme dilinde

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

Bir iletişim kutusunda liste, DOS Navigator'ınkiler gibi kendi çerçevesi olmadan durur (`framed: False`): iletişim
kutusunun çerçevesi yeterlidir ve kaydırma çubuğu son sütunu alır. `items` ve `cursor` başlangıç değeriyle verilir,
asla bağlanmaz: liste imleci kendisi hareket ettirir ve bir listenin değişmiş sayılması için yerinde değiştirilmesi
değil, yenisiyle değiştirilmesi gerekir (`schemes.items = [*schemes.items, "ember"]`).

## Python'da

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

`selected` imlecin altındaki öğedir (`schemes.selected == "nord"`), boş bir listede ise `None`.

Bir satırın ne dediği, çerçevenin başlıkları ve Enter'ın anlamı geçersiz kılınacak metotlardır:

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

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `items` | `[]` | Listelenenler. Başlangıç değeriyle verilir, asla bağlanmaz; değiştirmek için yenisiyle değiştirin. |
| `cursor` | `0` | İmlecin bulunduğu satır. Başlangıç değeriyle verilir, asla bağlanmaz. |
| `scroll` | `0` | Gösterilen ilk satır; imleci kendiliğinden izler. |
| `header` | `0` | Üst çerçevenin altında, sütun başlıkları için ayrılan satırlar. |
| `framed` | `True` | Listenin kendi çerçevesini çizip çizmediği; kapalıyken kaydırma çubuğu son sütunu alır. |
| `tooltips` | `[]` | Her öğe için bir araç ipucu (tooltip), öğelerin sırasıyla. |
| `page_keys` | `True` | PgUp ve PgDn'nin listeyi sayfa sayfa kaydırıp kaydırmadığı; kapalıyken dışarıya (bir sekme görünümüne) geçerler. |
| `error` | `None` | Satırların yerine gösterilen bir ileti. |

İmleç satırı yalnızca klavye listedeyken görünür.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| Up, Down | Önceki ya da sonraki satır |
| PgUp, PgDn | Bir sayfa yukarı ya da aşağı |
| Home, End | İlk ya da son satır |
| Enter | `choose()`: bir alt sınıf bir şey söyleyene kadar hiçbir şey |

Bir tıklama imleci taşır, basılı tutulan düğme onu sürükler ve kenarların ötesine kaydırır; çift tıklama `choose()`'dur;
fare tekerleği üç satır kaydırır.

## Ayrıca bakınız

- [`ListViewer`, kütüphane başvurusunda](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [İletişim kutuları ve denetim öğeleri](../09-dialogs-and-controls.md)
