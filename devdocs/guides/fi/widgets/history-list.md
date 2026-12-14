<!-- source: 712ab3f62a2c -->
# HistoryList

Aiemmin kirjoitettujen rivien luettelo, jonka syöttörivin vieressä oleva `▐↓▌`-painike avaa alas rivin päälle: Turbo
Visionin `THistory` ja `THistoryWindow`. Sinä sijoitat painikkeen, `History`-widgetin; luettelo, `HistoryList`, on se,
minkä painike avaa. Kaikki painikkeet, jotka nimeävät saman `history_id`-arvon, jakavat yhden luettelon, joka
säilytetään tietokannassa istunnosta toiseen.

![Find-valintaikkuna, jonka historia on avattu alas rivin päälle, kohdistin toisella kohdalla](../../en/widgets/shots/history-list.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Painike tulee heti rivinsä jälkeen ja nimeää rivin `link`-ominaisuudella. [Field](field.md) on teksti, rivi ja tämä
painike yhdessä: kentässä `history_id: "find"` riittää.

## Pythonilla

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` on varasto, jota jokainen painike käyttää: `add(id, text)` panee rivin päällimmäiseksi (luettelo säilyttää
kaksikymmentä, uusin ensin), `entries(id)` lukee yhden takaisin, `remove` ja `clear` unohtavat. Kuvan luettelo
avattiin alas `History.open()`-metodilla, kuten Down rivillä tekee. Se tallensi ensin rivin oman `on_key`-tekstin,
joten luettelo avautuu toiselle kohdalle, sitä edeltävälle.

Kirjoitetun muistamiseksi ei tarvitse tehdä muuta: valintaikkunan hyväksyminen tallentaa jokaisen rivin, jolla on
historia, ja sen peruuttaminen ei tallenna mitään. Kutsu `button.record()`, jos haluat tehdä sen itse.

### Kiinteä luettelo sen sijaan

Painike, jolle on annettu `choices`, avaa alas ne historian sijaan: luettelon, jonka ohjelma antaa, kuten käyttäjät,
joille tiedoston voi antaa. Se ei tallenna mitään, avautuu kohdalle, joka rivillä jo on, ja kirjoittaminen hakee
siitä.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Ominaisuudet

`History`, painike:

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md), jonka tekstin se muistaa ja korvaa. |
| `history_id` | `""` | Mikä luettelo; jokainen saman tunnisteen nimeävä painike jakaa sen. |
| `choices` | `[]` | Kiinteä luettelo, joka avataan alas historian sijaan, kun se ei ole tyhjä. |

`store` on `HistoryStore`, jota se lukee, `HISTORY`, ellei ohjelma anna toista. `HistoryList`, jonka se avaa alas, on
[ListViewer](list-viewer.md), joka on riviä yhden sarakkeen leveämpi kummaltakin puolelta ja kahdeksan riviä korkea,
valintaikkunaan rajattuna.

## Tapahtumat ja näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Down rivillä tai napsautus `▐↓▌`-painikkeeseen | Tallentaa rivin ja avaa luettelon alas |
| Enter, kaksoisnapsautus | Panee kohdan riville kokonaan valittuna, joten kirjoittaminen korvaa sen |
| Esc | Sulkee luettelon; rivi jää ennalleen |
| Del | Unohtaa kohdistimen alla olevan kohdan (vain historiasta) |
| Kirjoittaminen | Hakee `choices`-luettelosta: ensimmäinen kohta, joka alkaa niin |

## Katso myös

- [`History` ja `HistoryList` kirjastoviitteessä](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Tietokanta](../12-database.md)
