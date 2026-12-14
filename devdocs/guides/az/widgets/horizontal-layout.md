<!-- source: c5561b764015 -->
# HorizontalLayout

Uşaq elementlər yan-yana, soldan sağa, hər biri yerləşmə hündürlüyündə. Yerləşmə hər uşaq elementin enini özü
hesablayır, buna görə də onun uşaq elementləri `x`, `width` və ya `anchors` almır: hər biri `basis` və `grow` üslub
ipucları ilə yer istəyir. Yerləşmə özü heç nə çəkmir.

![Axtarış sətri: yazı, qalan yeri tutan daxiletmə sətri və düymə](../../en/widgets/shots/horizontal-layout.svg)

## Nişanlamada

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Dialoqu dartıb genişləndirin, yalnız daxiletmə sətri böyüyəcək. Heç nə deməyən uşaq elementin `grow: 1`-i olur və
qalan yeri qardaş elementləri ilə bərabər bölüşür. Üslub cədvəlinin qaydası bunu bütöv sinif üçün birdən deyir:
`Dialog Button { basis: 10; grow: 0 }`.

Hər uşaq element yerləşmə hündürlüyündədir. Sətir bir hündürlükdədir, buna görə də düymə `flat`-dır, çünki düymənin
kölgəsinə ikinci sətir lazımdır.

## Python-da

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Artıq qurulmuş vidcetdə `merge_style({"basis": 10, "grow": 0})` ipucları onda olanlara əlavə edir.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `spacing` | `0` | İki görünən uşaq element arasındakı boş xanalar. |
| `justify` | `"start"` | `start`, `center` və ya `end`: heç biri böyümədikdə və sətri doldurmadıqda uşaq elementlərin harada durduğu. |

Hər uşaq element yerləşmənin oxuduğu iki üslub ipucu daşıyır:

| İpucu | Standart | Nədir |
|---|---|---|
| `basis` | `0` | Uşaq elementin istədiyi xanalar, əvvəlcə, sıra ilə verilir. |
| `grow` | `1` | Hər basis verildikdən sonra qalan yerdəki çəkisi; `0` onu öz basis-ində saxlayır. |

Gizli uşaq elementə nə yer, nə də aralıq verilir. Uşaq elementin üslubunu dəyişmək və ya onu gizlətmək qalanlarını
yenidən düzür.

## Həmçinin baxın

- [`HorizontalLayout` kitabxana arayışında](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md#yerləşmələr)
