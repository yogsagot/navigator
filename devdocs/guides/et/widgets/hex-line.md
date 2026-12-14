<!-- source: 3ba862d1356b -->
# HexLine

Teise rea teksti baidid hex-paaridena, muudetavad hex-kujul: DOS Navigatori `THexLine`, mille vaaturi otsinguaken
*Otsing* paneb rea *Otsi* alla. See näitab ja muudab selle [InputLine](input-line.md)-i teksti, mille nimetab tema
`link`; kummassegi tippimine muudab mõlemat.

![Dialoogiaken tekstireaga ja selle all sama tekst hex-baitidena](../../en/widgets/shots/hex-line.svg)

## Märgistuses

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

## Pythonis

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

`data` hoiab baite. Need on tekst kodeeringus `encoding`, kuid hex-muudatus võib tekitada baite, mis selles
kodeeringus pole tekst (`FF` UTF-8-s): `data` hoiab need alles ja tekstirida näitab `U+FFFD` selle asemel, mis ei
dekodeeru. Lugege `data`, mitte teksti, kui teil on vaja just baite.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `link` | `None` | `InputLine`, mille teksti see näitab; märgistuses `id` samast dokumendist. |
| `encoding` | `"utf-8"` | Milline on tekst baitidena. |
| `data` | `b""` | Baidid, iga muudatusega tervikuna asendatud. |
| `cursor` | `0` | Bait, millel kursor on. |
| `low` | `False` | Kas kursor on baidi madalamal poolbaidil. |

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| `0`-`9`, `A`-`F` | Määrab kõrgema poolbaidi, siis madalama, siis liigub edasi; lõpust edasi lisatakse enne bait `00` |
| Left, Right | Liigub poolbaidi võrra |
| Backspace | Kustutab eelneva baidi (madalal poolbaidil kursori all oleva) |
| Delete | Kustutab kursori all oleva baidi |
| Up | Eelmine juhtelement, nagu Shift+Tab |

Iga muu prinditav klahv neelatakse. Tab, Enter ja Esc kuuluvad dialoogile. Kaks kursorit järgivad teineteist, ja rida
jääb peegeldatud ekraanil vasakult paremale.

## Vaata ka

- [`HexLine` teegi teatmikus](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
