<!-- source: 579f523063ca -->
# GridLayout

Bērni vienādās šūnās, noteikta kolonnu skaita platumā, aizpildīti rindu pēc rindas. Pats tas neko nezīmē: tas tikai
novieto savus bērnus, tāpēc šeit tas parādīts ar pogu tastatūriņu dialogā.

![Dialogs ar deviņām pogām režģī trīs reiz trīs](../../en/widgets/shots/grid-layout.svg)

## Iezīmēšanā

Bērniem nav `x`, `y` un izmēra: izkārtojums katram piešķir šūnu. Pats izkārtojums tiek novietots kā jebkurš cits
dialoga bērns.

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

Vēlāk pievienots bērns (`keys.add(...)`) vai paslēpts bērns (`button.visible = False`) pārkārto pārējos: paslēpts
bērns šūnu nesaņem.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `columns` | `1` | Cik šūnu ir rindā. Rindu ir tik, cik vajag redzamajiem bērniem. |
| `spacing` | `0` | Tukšas šūnas starp divām kolonnām un starp divām rindām. |

Katra kolonna ir tikpat plata kā jebkura cita un katra rinda tikpat augsta; šūnas, kas paliek pāri pēc dalīšanas,
tiek pēdējām kolonnām un rindām. Nav ne apvienotu šūnu, ne katrai kolonnai sava izmēra, un bērnu `basis` un `grow`
norādes tiek ignorētas.

## Skatīt arī

- [`GridLayout` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md#izkārtojumi)
