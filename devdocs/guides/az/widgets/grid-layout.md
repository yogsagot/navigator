<!-- source: 579f523063ca -->
# GridLayout

Uşaq elementlər bərabər xanalarda, sabit sayda sütun enində, sətir-sətir doldurulur. Özü heç nə çəkmir: yalnız uşaq
elementlərini yerləşdirir, ona görə də burada dialoqda düymələrdən ibarət klaviatura paneli saxlayan halda göstərilir.

![Üçə üç cədvəldə doqquz düyməsi olan dialoq](../../en/widgets/shots/grid-layout.svg)

## Nişanlamada

Uşaq elementlər nə `x`, nə `y`, nə də ölçü alır: yerləşmə hər birinə bir xana verir. Yerləşmənin özü dialoqun
istənilən digər uşaq elementi kimi yerləşdirilir.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Python-da

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Sonradan əlavə olunan (`keys.add(...)`) və ya gizlədilən (`button.visible = False`) uşaq element qalanlarını yenidən
düzür: gizli uşaq elementə xana verilmir.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `columns` | `1` | Bir sətirdə neçə xana olduğu. Sətirlər görünən uşaq elementlərə lazım olan qədərdir. |
| `spacing` | `0` | İki sütun arasında və iki sətir arasında boş xanalar. |

Hər sütun digərləri qədər enli, hər sətir digərləri qədər hündürdür; bölmədən artıq qalan xanalar son sütunlara və
sətirlərə gedir. Birləşdirilmiş xanalar və sütuna görə ölçülər yoxdur, uşaq elementlərin `basis` və `grow`
ipucları nəzərə alınmır.

## Həmçinin baxın

- [`GridLayout` kitabxana arayışında](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md#yerləşmələr)
