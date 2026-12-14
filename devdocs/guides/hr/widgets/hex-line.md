<!-- source: 3ba862d1356b -->
# HexLine

Bajtovi teksta drugog retka kao heksadecimalni parovi, uređivani heksadecimalno: DOS Navigatorov `THexLine`, koji
okvir preglednika *Traži* stavlja ispod polja *Traži*. Prikazuje i uređuje tekst retka [InputLine](input-line.md)
koji imenuje njegov `link`; tipkanje u bilo kojem od njih mijenja oba.

![Dijaloški okvir s retkom teksta i ispod njega istim tekstom kao heksadecimalnim bajtovima](../../en/widgets/shots/hex-line.svg)

## U označavanju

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

## U Pythonu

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

`data` drži bajtove. Oni su tekst u kodiranju `encoding`, ali heksadecimalno uređivanje može stvoriti bajtove koji u
njemu nisu tekst (`FF` u UTF-8): `data` ih čuva, a redak s tekstom prikazuje `U+FFFD` za ono što se ne može
dekodirati. Čitajte `data`, a ne tekst, kad su vam potrebni bajtovi.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `link` | `None` | `InputLine` čiji tekst ovaj prikazuje; u označavanju, `id` iz istog dokumenta. |
| `encoding` | `"utf-8"` | Kodiranje teksta u bajtove. |
| `data` | `b""` | Bajtovi, zamijenjeni u cijelosti pri svakoj izmjeni. |
| `cursor` | `0` | Bajt na kojem je pokazivač. |
| `low` | `False` | Je li pokazivač na donjoj polovici bajta (nibble). |

## Tipke

| Tipka | Što radi |
|---|---|
| `0`-`9`, `A`-`F` | Postavlja gornju polovicu, zatim donju, pa ide dalje; iza kraja najprije se dodaje bajt `00` |
| Left, Right | Pomak za pola bajta |
| Backspace | Briše bajt ispred (onaj pod pokazivačem, kad je na njegovoj donjoj polovici) |
| Delete | Briše bajt pod pokazivačem |
| Up | Prethodna kontrola, kao Shift+Tab |

Svaka druga tipka koja ispisuje znak se proguta. Tab, Enter i Esc pripadaju dijaloškom okviru. Dva pokazivača prate
jedan drugoga, a redak ostaje slijeva nadesno na zrcaljenom zaslonu.

## Vidi također

- [`HexLine` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
