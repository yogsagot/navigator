<!-- source: c5da391243bf -->
# InputLine

Egy sor szerkeszthető szöveg beszúrási jellel: a Turbo Vision `TInputLine`-ja. Általában egy párbeszédablakban
ül, gyakran egy [Field](field.md) belsejében, amely feliratot és előzménygombot ad hozzá.

![Beviteli sor egy párbeszédablakban, benne a „readme.txt” szöveggel](../../en/widgets/shots/input-line.svg)

## A jelölőnyelvben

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

A `value` kezdőértéket kap, soha nincs kötve: a widget minden billentyűleütéskor értéket ad neki. A kezdő szöveget
Pythonból adja meg (`dialog.new_name.value = "readme.txt"`), vagy konstruktor-kulcsszóargumentumként.

## Pythonban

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

A szöveget az `accept()`-ben vagy azután olvassa vissza, hogy a párbeszédablak válaszolt: `name.value`.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `value` | `""` | A szöveg. Kezdőértéket kap, soha nincs kötve. |
| `max_length` | `0` | A leghosszabb szöveg, amelyet elfogad; `0`, ha nincs korlát. |
| `password` | `False` | Minden karaktert `*` jelként mutat, és semmit sem másol belőle. |

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Left, Right, Home, End | Mozgatja a beszúrási jelet; Ctrl+Left/Right szavanként; Shifttel kijelöl |
| Backspace, Delete | Töröl egy karaktert vagy a kijelölést |
| Ctrl+Insert, Ctrl+C | Másolja a kijelölést |
| Shift+Insert, Ctrl+V | Beilleszt |
| Down | Legördíti az előzményeket, ha a sornak van ilyen |

Egy lenyomás a mutató alá teszi a beszúrási jelet, a húzás kijelöl, a dupla kattintás egy szót jelöl ki.

## Lásd még

- [`InputLine` a könyvtári referenciában](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
