<!-- source: 3ba862d1356b -->
# HexLine

Bajtet e tekstit të një rreshti tjetër si çifte heksadecimale, të redaktuara si heksadecimale: `THexLine` i DOS Navigator, të cilin kutia *Gjej* e shikuesit e vendos nën *Kërko*. Ai tregon dhe redakton tekstin e [InputLine](input-line.md) që emërton `link` i tij; shkrimi në cilindo prej tyre i ndryshon të dy.

![Një kuti dialogu me një rresht teksti dhe, poshtë tij, i njëjti tekst si bajte heksadecimale](../../en/widgets/shots/hex-line.svg)

## Në shënjim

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

## Në Python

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

`data` mban bajtet. Ato janë teksti në `encoding`, por një redaktim heksadecimal mund të krijojë bajte që nuk janë tekst në të (`FF` në UTF-8): `data` i ruan ato, dhe rreshti i tekstit tregon `U+FFFD` për atë që nuk dekodohet. Lexoni `data`, jo tekstin, kur ju duhen bajtet.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `link` | `None` | `InputLine` teksti i të cilit tregohet këtu; në shënjim, një `id` nga i njëjti dokument. |
| `encoding` | `"utf-8"` | Si shkruhet teksti në bajte. |
| `data` | `b""` | Bajtet, të zëvendësuara të gjitha në çdo redaktim. |
| `cursor` | `0` | Bajti ku ndodhet kursori. |
| `low` | `False` | Nëse kursori ndodhet në gjysmën e ulët (nibble) të bajtit. |

## Tastet

| Tasti | Çfarë bën |
|---|---|
| `0`-`9`, `A`-`F` | Cakton gjysmën e lartë, pastaj të ulëtën, pastaj kalon tutje; përtej fundit shtohet më parë një bajt `00` |
| Left, Right | Lëviz me një gjysmë bajti |
| Backspace | Fshin bajtin para (atë nën kursor, kur kursori është në gjysmën e ulët) |
| Delete | Fshin bajtin nën kursor |
| Up | Kontrolli i mëparshëm, si Shift+Tab |

Çdo tast tjetër që shtyp një shenjë gëlltitet. Tab, Enter dhe Esc i përkasin kutisë së dialogut. Të dy kursorët ndjekin njëri-tjetrin, dhe rreshti mbetet nga e majta në të djathtë në një ekran të pasqyruar.

## Shihni edhe

- [`HexLine` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
