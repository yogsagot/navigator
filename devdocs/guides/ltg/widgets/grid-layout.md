<!-- source: 579f523063ca -->
# GridLayout

Bārni vīnaidās šyunuos, nūteikta kolonu skaita plotumā, aizpyldeiti rindu piec rindys. Pats jis nikuo nazeimej: jis viņ izvītoj sovus bārnus, tuodēļ te jis ruodeits ar pogu tastaturu dialogā.

![Dialogs ar deveņom pogom treis reiz treis režgī](../../en/widgets/shots/grid-layout.svg)

## Īzeimēšonā

Bārni nadaboj ni `x`, ni `y`, ni leluma: izkuortuojums kotram dūd šyunu. Pats izkuortuojums teik nūvītuots kai kurs cyts dialoga bārns.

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

## Python kodā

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

Vāluok pīlikts bārns (`keys.add(...)`) voi paslāpts bārns (`button.visible = False`) puorkuortoj puorejūs: paslāpts bārns šyunys nadaboj.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `columns` | `1` | Cik šyunu ir rindā. Rindu ir tik, cik vajag radzamajim bārnim. |
| `spacing` | `0` | Tukšys šyunys storp divom kolonom i storp divom rindom. |

Kotra kolona ir tikpat plota kai kotra cyta i kotra rinda tikpat augsta; šyunys, kas palīk piec daleišonys, teik pādejom kolonom i rindom. Nav ni apvīnuotu šyunu, ni atsevišku kolonu lelumu, i bārnu mājīni `basis` i `grow` teik ignoreiti.

## Verīs ari

- [`GridLayout` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md#izkuortuojumi)
