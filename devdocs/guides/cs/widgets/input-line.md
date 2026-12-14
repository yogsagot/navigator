<!-- source: c5da391243bf -->
# InputLine

Jeden řádek upravitelného textu s textovým kurzorem: `TInputLine` z Turbo Vision. Obvykle je v dialogovém okně,
často uvnitř [Field](field.md), který přidá popisek a tlačítko historie.

![Vstupní řádek v dialogovém okně s textem „readme.txt“](../../en/widgets/shots/input-line.svg)

## Ve značkování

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

`value` se nastavuje počáteční hodnotou, nikdy se neváže: widget ji přiřazuje při každém stisku klávesy. Počáteční
text zadejte z Pythonu (`dialog.new_name.value = "readme.txt"`) nebo jako klíčový argument konstruktoru.

## V Pythonu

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

Text přečtěte zpět v `accept()` nebo poté, co dialogové okno odpoví: `name.value`.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `value` | `""` | Text. Nastavuje se počáteční hodnotou, nikdy se neváže. |
| `max_length` | `0` | Nejdelší text, který přijme; `0` znamená bez omezení. |
| `password` | `False` | Každý znak zobrazí jako `*` a nic z něj nezkopíruje. |

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Left, Right, Home, End | Posun textového kurzoru; Ctrl+Left/Right po slovech; se Shift výběr |
| Backspace, Delete | Smaže znak nebo výběr |
| Ctrl+Insert, Ctrl+C | Zkopíruje výběr |
| Shift+Insert, Ctrl+V | Vloží |
| Down | Rozbalí historii, má-li ji řádek |

Stisk tlačítka myši umístí textový kurzor pod ukazatel, tažení vybírá a dvojklik vybere slovo.

## Viz také

- [`InputLine` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
