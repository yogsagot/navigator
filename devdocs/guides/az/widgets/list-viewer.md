<!-- source: 5b7e60cc24ee -->
# ListViewer

Öz çərçivəsi içində kursorlu sürüşən siyahı: Turbo Vision-un `TListViewer`-i. Sətirlərini özü çəkir, ona görə də
sətir istənilən qiymətdir, heç vaxt vidcet deyil; siyahı sətirlərindən uzun olanda sağ çərçivədə sürüşdürmə zolağı
görünür. [TreeView](tree-view.md), [FileList](file-list.md) və [HistoryList](history-list.md) bu cür siyahılardır.

![Dialoqda rəng sxemləri siyahısı, kursor "nord" üzərində](../../en/widgets/shots/list-viewer.svg)

## Nişanlamada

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

Dialoqda siyahı öz çərçivəsi olmadan olur (`framed: False`), DOS Navigator-da olduğu kimi: dialoqun çərçivəsi
kifayətdir və sürüşdürmə zolağı son sütunu tutur. `items` və `cursor` başlanğıc qiymət alır, heç vaxt bağlanmır:
kursoru siyahı özü hərəkət etdirir, siyahı isə dəyişmiş sayılması üçün yerində dəyişdirilmir, əvəz olunur
(`schemes.items = [*schemes.items, "ember"]`).

## Python-da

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

`selected` kursorun altındakı elementdir (`schemes.selected == "nord"`), boş siyahıda isə `None`.

Sətrin nə dediyi, çərçivənin başlıqları və Enter-in mənası yenidən təyin olunan metodlardır:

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

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `items` | `[]` | Siyahıda olanlar. Başlanğıc qiymət alır, heç vaxt bağlanmır; dəyişmək üçün onu əvəz edin. |
| `cursor` | `0` | Kursorun olduğu sətir. Başlanğıc qiymət alır, heç vaxt bağlanmır. |
| `scroll` | `0` | Göstərilən ilk sətir; kursoru özü izləyir. |
| `header` | `0` | Sütun başlıqları üçün yuxarı çərçivənin altında saxlanan sətirlər. |
| `framed` | `True` | Siyahının öz çərçivəsini çəkib-çəkmədiyi; söndürüləndə sürüşdürmə zolağı son sütunu tutur. |
| `tooltips` | `[]` | Hər element üçün bir ipucu, elementlərin sırası ilə. |
| `page_keys` | `True` | PgUp və PgDn-in siyahını səhifə-səhifə vərəqləyib-vərəqləmədiyi; söndürüləndə onlar xaricə (tab görünüşünə) ötürülür. |
| `error` | `None` | Sətirlərin yerində göstərilən mesaj. |

Kursor sətri yalnız siyahıda klaviatura olanda görünür.

## Düymələr

| Düymə | Nə edir |
|---|---|
| Up, Down | Əvvəlki və ya növbəti sətir |
| PgUp, PgDn | Bir səhifə yuxarı və ya aşağı |
| Home, End | İlk və ya son sətir |
| Enter | `choose()`: alt sinif bir şey deyənə qədər heç nə |

Klik kursoru hərəkət etdirir, basılı saxlanan düymə onu sürükləyir və kənarlardan o yana sürüşdürür; cüt klik
`choose()`-dur; təkər üç sətir sürüşdürür.

## Həmçinin baxın

- [`ListViewer` kitabxana arayışında](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
