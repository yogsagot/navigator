<!-- source: 3ba862d1356b -->
# HexLine

Bajty tekstu innego wiersza jako pary szesnastkowe, edytowane szesnastkowo: `THexLine` z DOS Navigatora, który okno
*Szukaj* podglądu umieszcza pod polem *Szukaj*. Pokazuje i edytuje tekst [InputLine](input-line.md) wskazanego przez
swój `link`; pisanie w którymkolwiek z nich zmienia oba.

![Okno dialogowe z wierszem tekstu, a pod nim ten sam tekst jako bajty szesnastkowe](../../en/widgets/shots/hex-line.svg)

## W znacznikach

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

## W Pythonie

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

`data` przechowuje bajty. Są one tekstem w kodowaniu `encoding`, ale edycja szesnastkowa może utworzyć bajty, które
w nim tekstem nie są (`FF` w UTF-8): `data` je zachowuje, a wiersz tekstu pokazuje `U+FFFD` w miejscu tego, czego nie
da się zdekodować. Gdy potrzebne są bajty, należy czytać `data`, a nie tekst.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `link` | `None` | `InputLine`, którego tekst pokazuje; w znacznikach `id` z tego samego dokumentu. |
| `encoding` | `"utf-8"` | Kodowanie tekstu na bajty. |
| `data` | `b""` | Bajty, zastępowane w całości przy każdej edycji. |
| `cursor` | `0` | Bajt, na którym jest kursor. |
| `low` | `False` | Czy kursor jest na młodszej połówce bajtu. |

## Klawisze

| Klawisz | Co robi |
|---|---|
| `0`-`9`, `A`-`F` | Ustawia starszą połówkę, potem młodszą, potem przechodzi dalej; za końcem najpierw dodaje bajt `00` |
| Left, Right | O jedną połówkę bajtu |
| Backspace | Usuwa poprzedni bajt (ten pod kursorem, gdy kursor jest na jego młodszej połówce) |
| Delete | Usuwa bajt pod kursorem |
| Up | Poprzednia kontrolka, jak Shift+Tab |

Każdy inny klawisz drukowalny jest pochłaniany. Tab, Enter i Esc należą do okna dialogowego. Oba kursory podążają za
sobą, a wiersz pozostaje od lewej do prawej na lustrzanym ekranie.

## Zobacz też

- [`HexLine` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
