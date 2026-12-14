<!-- source: 3ba862d1356b -->
# HexLine

Octeții textului altei linii ca perechi hexazecimale, editați în hexazecimal: `THexLine` din DOS Navigator, pe care caseta *Căutare* a vizualizatorului o pune sub *Caută*. Arată și editează textul [InputLine](input-line.md)-ului numit de `link`; tastarea în oricare dintre ele le schimbă pe amândouă.

![O casetă de dialog cu o linie de text și, sub ea, același text ca octeți hexazecimali](../../en/widgets/shots/hex-line.svg)

## În marcaj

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

## În Python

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

`data` conține octeții. Ei sunt textul în `encoding`, dar o editare hexazecimală poate produce octeți care nu sunt text în această codificare (`FF` în UTF-8): `data` îi păstrează, iar linia de text arată `U+FFFD` pentru ce nu se poate decoda. Citiți `data`, nu textul, când vă interesează octeții.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `link` | `None` | `InputLine`-ul al cărui text îl arată; în marcaj, un `id` din același document. |
| `encoding` | `"utf-8"` | Ce este textul în octeți. |
| `data` | `b""` | Octeții, înlocuiți în întregime la fiecare editare. |
| `cursor` | `0` | Octetul pe care se află cursorul. |
| `low` | `False` | Dacă cursorul se află pe semioctetul inferior al octetului. |

## Taste

| Tastă | Ce face |
|---|---|
| `0`-`9`, `A`-`F` | Setează semioctetul superior, apoi pe cel inferior, apoi trece mai departe; după sfârșit se adaugă mai întâi un octet `00` |
| Left, Right | Se mută cu un semioctet |
| Backspace | Șterge octetul dinainte (pe cel de sub cursor, când acesta e pe semioctetul inferior) |
| Delete | Șterge octetul de sub cursor |
| Up | Controlul anterior, ca Shift+Tab |

Orice altă tastă tipăribilă este ignorată. Tab, Enter și Esc sunt ale casetei de dialog. Cele două cursoare se urmează unul pe altul, iar linia rămâne de la stânga la dreapta pe un ecran oglindit.

## Vedeți și

- [`HexLine` în referința bibliotecii](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
