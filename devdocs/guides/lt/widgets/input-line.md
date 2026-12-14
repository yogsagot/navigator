<!-- source: c5da391243bf -->
# InputLine

Viena redaguojamo teksto eilutė su teksto žymekliu: Turbo Vision `TInputLine`. Paprastai ji būna dialogo lange,
dažnai [Field](field.md) viduje, kuris prideda antraštę ir istorijos mygtuką.

![Įvesties eilutė dialogo lange su „readme.txt“](../../en/widgets/shots/input-line.svg)

## Žymėjime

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

`value` gauna pradinę reikšmę, bet niekada nesusiejama: valdiklis ją priskiria kiekvieną kartą paspaudus klavišą.
Pradinį tekstą nurodykite iš Python (`dialog.new_name.value = "readme.txt"`) arba kaip konstruktoriaus raktinį
argumentą.

## Python kalba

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

Tekstą perskaitykite `accept()` metode arba dialogo langui atsakius: `name.value`.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `value` | `""` | Tekstas. Gauna pradinę reikšmę, niekada nesusiejamas. |
| `max_length` | `0` | Ilgiausias priimamas tekstas; `0` – be ribos. |
| `password` | `False` | Kiekvieną simbolį rodo kaip `*` ir nieko iš jo nekopijuoja. |

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Left, Right, Home, End | Perkelia teksto žymeklį; Ctrl+Left/Right – žodžiais; su Shift – žymi |
| Backspace, Delete | Ištrina simbolį arba pažymėtą tekstą |
| Ctrl+Insert, Ctrl+C | Kopijuoja pažymėtą tekstą |
| Shift+Insert, Ctrl+V | Įklijuoja |
| Down | Išskleidžia istoriją, kai eilutė ją turi |

Paspaudimas pele padeda teksto žymeklį po rodykle, vilkimas žymi, o dvigubas spustelėjimas pažymi žodį.

## Taip pat žr.

- [`InputLine` bibliotekos žinyne](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
