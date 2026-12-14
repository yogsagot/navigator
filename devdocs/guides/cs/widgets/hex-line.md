<!-- source: 3ba862d1356b -->
# HexLine

Bajty textu jiného řádku jako šestnáctkové dvojice, upravované šestnáctkově: `THexLine` z DOS Navigatoru, který
okno *Hledat* prohlížeče umisťuje pod pole *Hledat*. Ukazuje a upravuje text [InputLine](input-line.md), který
jmenuje jeho `link`; psaní v kterémkoli z nich mění oba.

![Dialogové okno s textovým řádkem a pod ním týž text jako šestnáctkové bajty](../../en/widgets/shots/hex-line.svg)

## Ve značkování

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## V Pythonu

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` drží bajty. Jsou to text v kódování `encoding`, ale šestnáctková úprava může vytvořit bajty, které v něm
žádným textem nejsou (`FF` v UTF-8): `data` je zachová a textový řádek ukáže `U+FFFD` za to, co nejde dekódovat.
Když chcete bajty, čtěte `data`, ne text.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `link` | `None` | `InputLine`, jehož text ukazuje; ve značkování `id` ze stejného dokumentu. |
| `encoding` | `"utf-8"` | Čím je text v bajtech. |
| `data` | `b""` | Bajty, při každé úpravě nahrazené celé. |
| `cursor` | `0` | Bajt, na kterém je kurzor. |
| `low` | `False` | Zda je kurzor na dolní půlce (nibblu) bajtu. |

## Klávesy

| Klávesa | Co dělá |
|---|---|
| `0`-`9`, `A`-`F` | Nastaví horní půlku bajtu, pak dolní a pak postoupí; za koncem se nejdřív přidá bajt `00` |
| Left, Right | Posun o půlku bajtu |
| Backspace | Smaže bajt před kurzorem (na dolní půlce ten pod kurzorem) |
| Delete | Smaže bajt pod kurzorem |
| Up | Předchozí ovládací prvek, jako Shift+Tab |

Každá jiná tisknutelná klávesa se spolkne. Tab, Enter a Esc patří dialogovému oknu. Oba kurzory se navzájem
následují a řádek zůstává zleva doprava i na zrcadlené obrazovce.

## Viz také

- [`HexLine` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
