<!-- source: c5da391243bf -->
# InputLine

O linie de text editabil cu un cursor de text (caret): `TInputLine` din Turbo Vision. De obicei stă într-o casetă de
dialog, adesea în interiorul unui [Field](field.md), care adaugă un titlu și un buton de istoric.

![O linie de introducere într-o casetă de dialog, care conține „readme.txt”](../../en/widgets/shots/input-line.svg)

## În marcaj

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` primește o valoare inițială, nu se leagă: widgetul o atribuie la fiecare apăsare de tastă. Dați un text de
pornire din Python (`dialog.new_name.value = "readme.txt"`) sau ca argument cu nume al constructorului.

## În Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Citiți textul înapoi din `accept()` sau după ce răspunde caseta de dialog: `name.value`.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `value` | `""` | Textul. Primește o valoare inițială, nu se leagă. |
| `max_length` | `0` | Cel mai lung text pe care îl acceptă; `0` pentru nicio limită. |
| `password` | `False` | Afișează fiecare caracter ca `*` și nu copiază nimic din el. |

## Taste

| Tastă | Ce face |
|---|---|
| Left, Right, Home, End | Mută cursorul de text; Ctrl+Left/Right pe cuvinte; cu Shift, selectează |
| Backspace, Delete | Șterge un caracter sau selecția |
| Ctrl+Insert, Ctrl+C | Copiază selecția |
| Shift+Insert, Ctrl+V | Lipește |
| Down | Desfășoară istoricul, când linia are unul |

O apăsare pune cursorul de text sub indicatorul mouse-ului, o tragere selectează, iar un dublu clic selectează un
cuvânt.

## Vedeți și

- [`InputLine` în referința bibliotecii](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
