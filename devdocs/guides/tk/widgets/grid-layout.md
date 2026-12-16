<!-- source: 579f523063ca -->
# GridLayout

Belli sanly sütün giňliginde, hatar-hatar doldurylýan deň öýjüklerdäki çagalar. Ol özi hiç zat çyzmaýar: diňe öz
çagalaryny ýerleşdirýär, şonuň üçin bu ýerde dialog penjiresinde düwmelerden ybarat klawiş paneli saklaýan görnüşde
görkezilýär.

![Üçe üç gözenekde dokuz düwmeli dialog penjiresi](../../en/widgets/shots/grid-layout.svg)

## Belgilemede

Çagalar `x`, `y` ýa-da ölçeg almaýar: ýerleşiş olaryň her birine bir öýjük berýär. Ýerleşişiň özi dialog
penjiresiniň islendik beýleki çagasy ýaly ýerleşdirilýär.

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

Soňra goşulan çaga (`keys.add(...)`) ýa-da gizlenen çaga (`button.visible = False`) galanlaryny täzeden ýerleşdirýär:
gizlenen çaga öýjük almaýar.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `columns` | `1` | Bir hatarda näçe öýjük bolýandygy. Hatarlar görünýän çagalaryň talap edişi ýaly köp bolýar. |
| `spacing` | `0` | Iki sütüniň arasyndaky we iki hataryň arasyndaky boş öýjükler. |

Her sütün beýlekiler ýaly giň, her hatar beýlekiler ýaly beýik; bölmekden artyp galan öýjükler soňky sütünlere we
hatarlara gidýär. Birleşdirilen öýjükler (span) we aýratyn sütün ölçegleri ýok, çagalaryň `basis` we `grow`
maslahatlary bolsa hasaba alynmaýar.

## Şeýle hem serediň

- [`GridLayout` kitaphana salgylanmasynda](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md#ýerleşişler)
