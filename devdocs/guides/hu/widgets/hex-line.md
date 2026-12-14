<!-- source: 3ba862d1356b -->
# HexLine

Egy másik sor szövegének bájtjai hexadecimális párokként, hexában szerkesztve: a DOS Navigator `THexLine`-ja, amelyet
a megjelenítő *Keresés* doboza a *Keresés* mező alá tesz. Annak az [InputLine](input-line.md)-nak a szövegét mutatja
és szerkeszti, amelyet a `link`-je megnevez; bármelyikbe gépelve mindkettő megváltozik.

![Egy párbeszédablak egy szövegsorral, alatta ugyanaz a szöveg hexabájtokként](../../en/widgets/shots/hex-line.svg)

## A jelölőnyelvben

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

## Pythonban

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

A `data` tartja a bájtokat. Ezek a szöveg az `encoding` kódolásban, de egy hexaszerkesztés olyan bájtokat is
létrehozhat, amelyek abban nem szöveg (`FF` UTF-8-ban): a `data` megtartja őket, a szövegsor pedig `U+FFFD`-t mutat
ott, ami nem dekódolható. Ha a bájtokra van szüksége, a `data`-t olvassa, ne a szöveget.

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `link` | `None` | Az `InputLine`, amelynek szövegét ez mutatja; jelölésben egy `id` ugyanabból a dokumentumból. |
| `encoding` | `"utf-8"` | Milyen bájtokként áll a szöveg. |
| `data` | `b""` | A bájtok, minden szerkesztéskor egészében lecserélve. |
| `cursor` | `0` | A bájt, amelyen a kurzor áll. |
| `low` | `False` | A kurzor a bájt alsó félbájtján áll-e. |

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| `0`-`9`, `A`-`F` | Beállítja a felső félbájtot, majd az alsót, aztán továbblép; a végén túl előbb egy `00` bájtot fűz hozzá |
| Left, Right | Egy félbájtot lép |
| Backspace | Törli az előző bájtot (az alsó félbájton a kurzor alattit) |
| Delete | Törli a kurzor alatti bájtot |
| Up | Az előző vezérlőelem, mint a Shift+Tab |

Minden más nyomtatható billentyűt elnyel. A Tab, az Enter és az Esc a párbeszédablaké. A két kurzor követi egymást,
és tükrözött képernyőn is balról jobbra marad a sor.

## Lásd még

- [`HexLine` a könyvtári referenciában](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
