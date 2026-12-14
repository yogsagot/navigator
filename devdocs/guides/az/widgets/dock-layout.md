<!-- source: c47ab470ac06 -->
# DockLayout

Kənarlara yapışdırılmış uşaq elementlər, ortada qalan yer isə doldurulur. Hər uşaq element harada olduğunu `dock`
üslub ipucu ilə, nə qədər qalın olduğunu isə `basis` ilə deyir. Özü heç nə çəkmir; burada dialoqda iki siyahı və iki
sətir mətn saxlayır.

![Yuxarıda bir sətir, aşağıda bir sətir, solda bir siyahı və qalan yeri dolduran bir siyahı yapışdırılmış dialoq](../../en/widgets/shots/dock-layout.svg)

## Nişanlamada

İpucları uşaq elementin `style:` blokuna yazılır. Kənar uşaq elementlər öz zolaqlarını qalan yerdən gəldikləri
ardıcıllıqla kəsir, ona görə də birinci `top` ən yuxarıdadır, ondan sonra gələn `left` isə onun altından başlayır.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Python-da

Eyni ipucları `merge_style` ilə verilir, xəritə (mapping) və ya bəyannamə sətri kimi:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Hər uşaq elementdən oxunan ipucları

| İpucu | Standart | Nədir |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` və ya `none`. |
| `basis` | `0` | Uşaq elementin öz kənarı boyunca qalınlığı: `top` və `bottom` üçün sətirlər, `left` və `right` üçün sütunlar. |

- Hər `fill` uşaq element qalan **eyni** düzbucaqlını alır, ona görə də onlardan bir neçəsi qatlardır, sonrakı
  əvvəlkinin üstündən çəkilir; uşaq elementlər arasında harada gəlmələrindən asılı olmayaraq, bütün kənarlardan sonra
  yerləşdirilirlər.
- `none` uşaq elementin həndəsəsinə toxunmur: qalanların üzərində üzən bir şey üçün.
- Gizli uşaq element zolaq almır, onun yerini digərləri tutur.

Yerləşmənin öz xassələri yoxdur.

## Həmçinin baxın

- [`DockLayout` kitabxana arayışında](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md#yerləşmələr)
