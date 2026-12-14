<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Rivi, jonka numeroilla on kiinteät paikat: päivämäärä, kellonaika, tiedoston tila. Erottimet ovat osa riviä, eikä
niiden päälle voi kirjoittaa; vain numero menee sisään, sille varattuun paikkaan. Pohjalla on
[InputLine](input-line.md), joten se sopii sinne, minne syöttörivikin.

![Kaksi maskattua riviä valintaikkunassa: päivämäärä ja oktaalinen tiedoston tila](../../en/widgets/shots/masked-line.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` on muoto: `9` on numeron paikka, `A` 12 tunnin kellonajan `am`/`pm`-merkinnän `a`:n tai `p`:n paikka, ja
kaikki muu piirretään sellaisenaan ja ohitetaan. `mask_for("%d-%m-%Y")` (samassa moduulissa) johtaa maskin
`strftime`-muodosta.

## Pythonilla

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` on koko teksti erottimineen. Tyhjä rivi pysyy tyhjänä, kunnes siihen tulee numero; sen jälkeen tyhjä paikka
on välilyönti, joten tarkista `value` ennen kuin luet sen päivämääränä.

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `mask` | `""` | Muoto: `9` numeron paikka, `A` `am`/`pm`-paikka, kaikki muu kirjaimellisesti. |
| `base` | `10` | Mitä numeroita paikka ottaa, `0`–`base - 1`; tiedoston tilalle kahdeksan. |
| `page_keys` | `True` | Askeltavatko PgUp ja PgDn paikkaa kymmenellä; pois päältä ne välittyvät ulospäin. |
| `value` | `""` | Teksti, kuten [InputLine](input-line.md)-rivillä. |

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Numero | Korvaa tekstikohdistimen alla olevan paikan; tekstikohdistin siirtyy seuraavaan |
| `a`, `p` | Asettaa `am`/`pm`-paikan, missä tekstikohdistin onkin |
| Left, Right, Home, End | Siirtyy paikkojen välillä |
| Up, Down | Askeltaa tekstikohdistimen alla olevaa lukua paikan arvolla, siirtäen ja kiertäen |
| PgUp, PgDn | Askeltaa kymmenkertaisesti |
| Delete, Backspace | Tyhjentää tekstikohdistimen alla olevan paikan; Backspace siirtyy sitten taaksepäin |
| Alt+Down | Avaa painikkeensa valitsimen alas, [DateField](date-field.md)- tai [TimeField](time-field.md)-kentässä |

Kaikki muut näppäimet torjutaan, kirjaimet ja liittämiset mukaan lukien, valintaikkunan omia lukuun ottamatta.

## Katso myös

- [`MaskedLine` kirjastoviitteessä](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
