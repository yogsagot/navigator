<!-- source: c5da391243bf -->
# InputLine

Jeden wiersz edytowalnego tekstu z karetką: `TInputLine` z Turbo Vision. Zwykle stoi w oknie dialogowym, często
wewnątrz [Field](field.md), który dodaje podpis i przycisk historii.

![Wiersz wprowadzania w oknie dialogowym z tekstem „readme.txt”](../../en/widgets/shots/input-line.svg)

## W znacznikach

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

`value` się ustawia, nigdy nie wiąże: widżet przypisuje je przy każdym naciśnięciu klawisza. Tekst początkowy podaje
się z Pythona (`dialog.new_name.value = "readme.txt"`) albo jako argument nazwany konstruktora.

## W Pythonie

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

Tekst odczytuje się w `accept()` albo po odpowiedzi okna dialogowego: `name.value`.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `value` | `""` | Tekst. Ustawiany, nigdy wiązany. |
| `max_length` | `0` | Najdłuższy tekst, jaki przyjmuje; `0` oznacza brak limitu. |
| `password` | `False` | Pokazuje każdy znak jako `*` i niczego z niego nie kopiuje. |

## Klawisze

| Klawisz | Co robi |
|---|---|
| Left, Right, Home, End | Przesuwają karetkę; Ctrl+Left/Right o słowa; z Shift zaznaczają |
| Backspace, Delete | Usuwają znak albo zaznaczenie |
| Ctrl+Insert, Ctrl+C | Kopiują zaznaczenie |
| Shift+Insert, Ctrl+V | Wklejają |
| Down | Rozwija historię, gdy wiersz ją ma |

Naciśnięcie przycisku myszy stawia karetkę pod wskaźnikiem, przeciągnięcie zaznacza, a dwuklik zaznacza słowo.

## Zobacz też

- [`InputLine` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
