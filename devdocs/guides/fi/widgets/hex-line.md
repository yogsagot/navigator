<!-- source: 3ba862d1356b -->
# HexLine

Toisen rivin tekstin tavut heksadesimaalipareina, heksadesimaalina muokattuina: DOS Navigatorin `THexLine`, jonka
katselimen *Etsi*-ruutu sijoittaa kentän *Etsi* alle. Se näyttää ja muokkaa sen [InputLine](input-line.md)-rivin
tekstiä, jonka sen `link` nimeää; kirjoittaminen kumpaan tahansa muuttaa molempia.

![Valintaikkuna, jossa on tekstirivi ja sen alla sama teksti heksadesimaalitavuina](../../en/widgets/shots/hex-line.svg)

## Merkintäkielellä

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

## Pythonilla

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

`data` sisältää tavut. Ne ovat teksti merkistökoodauksessa `encoding`, mutta heksadesimaalimuokkaus voi tuottaa
tavuja, jotka eivät ole siinä tekstiä (`FF` UTF-8:ssa): `data` säilyttää ne, ja tekstirivi näyttää `U+FFFD` sen
kohdalla, mitä ei voi purkaa. Lue `data` eikä tekstiä, kun haluat nimenomaan tavut.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `link` | `None` | `InputLine`, jonka tekstiä tämä näyttää; merkintäkielessä saman dokumentin `id`. |
| `encoding` | `"utf-8"` | Missä koodauksessa teksti on tavuina. |
| `data` | `b""` | Tavut, korvattuina kokonaan jokaisella muokkauksella. |
| `cursor` | `0` | Tavu, jonka kohdalla kohdistin on. |
| `low` | `False` | Onko kohdistin tavun alemmassa puolitavussa. |

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| `0`-`9`, `A`-`F` | Asettaa ylemmän puolitavun, sitten alemman, sitten siirtyy eteenpäin; lopun jälkeen lisätään ensin `00`-tavu |
| Left, Right | Siirtyy puolitavun verran |
| Backspace | Poistaa edellisen tavun (alemmassa puolitavussa kohdistimen alla olevan) |
| Delete | Poistaa kohdistimen alla olevan tavun |
| Up | Edellinen ohjausobjekti, kuten Shift+Tab |

Muut tulostettavat näppäimet niellään. Tab, Enter ja Esc kuuluvat valintaikkunalle. Kaksi kohdistinta seuraavat
toisiaan, ja rivi pysyy vasemmalta oikealle myös peilatulla näytöllä.

## Katso myös

- [`HexLine` kirjastoviitteessä](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
