<!-- source: c5da391243bf -->
# InputLine

Jedan redak teksta koji se može uređivati, s pokazivačem teksta (caret): Turbo Visionov `TInputLine`. Obično stoji u dijaloškom okviru, često unutar widgeta [Field](field.md), koji dodaje natpis i gumb povijesti.

![Redak za unos u dijaloškom okviru, s tekstom „readme.txt“](../../en/widgets/shots/input-line.svg)

## U označavanju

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

`value` dobiva početnu vrijednost, nikad se ne veže: widget ga dodjeljuje pri svakom pritisku tipke. Početni tekst zadajte iz Pythona (`dialog.new_name.value = "readme.txt"`) ili kao ključni argument konstruktora.

## U Pythonu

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

Tekst pročitajte natrag iz `accept()` ili nakon što dijaloški okvir odgovori: `name.value`.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `value` | `""` | Tekst. Dobiva početnu vrijednost, nikad se ne veže. |
| `max_length` | `0` | Najdulji tekst koji prihvaća; `0` znači bez ograničenja. |
| `password` | `False` | Prikazuje svaki znak kao `*` i ništa od njega ne kopira. |

## Tipke

| Tipka | Što radi |
|---|---|
| Left, Right, Home, End | Pomiču pokazivač teksta; Ctrl+Left/Right po riječima; uz Shift odabiru |
| Backspace, Delete | Brišu znak ili odabir |
| Ctrl+Insert, Ctrl+C | Kopiraju odabir |
| Shift+Insert, Ctrl+V | Lijepe |
| Down | Otvara povijest, kad je redak ima |

Pritisak miša stavlja pokazivač teksta pod pokazivač miša, povlačenje odabire, a dvoklik odabire riječ.

## Vidi također

- [`InputLine` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
