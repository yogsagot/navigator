<!-- source: ae6b7e0dd26f -->
# ButtonRow

Dialoqun öz düymələr sırası: hər düymə eyni enlidə, aralarında iki xana, mərkəzə düzülmüş. Dialoqun əks halda əl ilə
yerləşdirəcəyi düymələri yerləşdirən [HorizontalLayout](horizontal-layout.md).

![Üç düymədən ibarət öz sırası olan dialoq: Replace, Skip və Cancel](../../en/widgets/shots/button-row.svg)

## Nişanlamada

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` dialoqun öz OK və Ləğv et düymələrini götürür; `buttons_row` isə əvəzində bunları sadalayır, ona
görə də onlar dialoqun özününküləri kimi keçid sırasında sonda gəlir.

## Python-da

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `button_width` | `11` | Hər düymənin aldığı xanalar (doqquzu üz və işarələr üçün, biri kölgə üçün, biri boşluq üçün); `0` hər birinin ölçüsünü başlığına görə təyin edir. |
| `spacing` | `2` | İki düymə arasındakı xanalar. |
| `justify` | `"center"` | Sıranın harada durduğu; heç nə böyümür, ona görə də düymələr mərkəzdə qalır. |

Başqa cür deməsə, sıra iki sətir hündürlüyündədir. Uşaq elementin öz `style:`-ındakı `basis` (və `grow`)
`button_width`-dən üstündür, gizli düymə isə öz yerini verir ki, qalanları mərkəzdə qalsın.

## Həmçinin baxın

- [`ButtonRow` kitabxana arayışında](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
