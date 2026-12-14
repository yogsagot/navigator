<!-- source: c5da391243bf -->
# InputLine

Jeden riadok upraviteľného textu s textovým kurzorom: `TInputLine` z Turbo Vision. Zvyčajne je v dialógovom okne,
často vo vnútri [Field](field.md), ktoré pridá popis a tlačidlo histórie.

![Vstupný riadok v dialógovom okne s textom „readme.txt“](../../en/widgets/shots/input-line.svg)

## V značkovaní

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

`value` sa nastavuje počiatočnou hodnotou, nikdy sa neviaže: widget ho priraďuje pri každom stlačení klávesu.
Počiatočný text zadajte z Pythonu (`dialog.new_name.value = "readme.txt"`) alebo ako kľúčové slovo konštruktora.

## V Pythone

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

Text prečítajte späť v `accept()` alebo po odpovedi dialógového okna: `name.value`.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `value` | `""` | Text. Nastavuje sa počiatočnou hodnotou, nikdy sa neviaže. |
| `max_length` | `0` | Najdlhší text, ktorý prijme; `0` bez obmedzenia. |
| `password` | `False` | Každý znak zobrazí ako `*` a nič z neho nekopíruje. |

## Klávesy

| Kláves | Čo robí |
|---|---|
| Left, Right, Home, End | Presunú textový kurzor; Ctrl+Left/Right po slovách; so Shift vyberajú |
| Backspace, Delete | Zmažú znak alebo výber |
| Ctrl+Insert, Ctrl+C | Skopírujú výber |
| Shift+Insert, Ctrl+V | Vložia |
| Down | Rozbalí históriu, ak ju riadok má |

Stlačenie tlačidla myši presunie textový kurzor pod ukazovateľ, ťahanie vyberá a dvojité kliknutie vyberie slovo.

## Pozri tiež

- [`InputLine` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
