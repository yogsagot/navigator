<!-- source: f2df04e013b9 -->
# FileDialog

Kokonainen valintaikkuna tiedoston nimeämiseen, kirjoittamalla tai poimimalla se hakemistosta, jossa se on: DOS
Navigatorin `TFileDialog`. Siinä on nimirivi historioineen, [FileList](file-list.md) hakemistoille ja toinen
tiedostoille, tietoruutu sekä OK, Peruuta ja Ohje. Suorita se, niin se vastaa koko polulla tai `None`.

![Tiedostovalintaikkuna, joka luettelee kirjan hakemiston, kohdistin tiedoston "notes.md" kohdalla](../../en/widgets/shots/file-dialog.svg)

## Merkintäkielellä

`FileDialog` on itse merkintäkielinen komponentti, joten samanmuotoinen valintaikkuna on siitä periytyvä dokumentti.
Sen lapset säilyttävät tunnisteensa: `target` (nimen [Field](field.md)), `dirs` ja `files` (luettelot), `info`
(ruutu) sekä `pick`, `abandon` ja `helper` (painikkeet).

```nml
from navml.widgets.dialog.file_dialog import FileDialog

#: Save a palette: the same dialog, its button called Save.
SavePaletteDialog(FileDialog):
    title: "Save palette"
```

```python
from navml.widgets.dialog.file_dialog import FileDialog


class SavePaletteDialog(FileDialog):  # the hand-written half
    def __init__(self, **kwargs) -> None:
        super().__init__(label="~F~ile name", wildcard="*.nss", ok_text="~S~ave", **kwargs)
```

## Pythonilla

<!-- shot: 64x21 -->
```python
import os
import tempfile
import time
from pathlib import Path

from navml.widgets.dialog.file_dialog import FileDialog

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> FileDialog:
    with tempfile.TemporaryDirectory() as scratch:
        book = Path(scratch)
        for name in ("drafts", "images"):
            (book / name).mkdir()
        for name, size in (("chapter-1.md", 18_204), ("chapter-2.md", 21_977),
                           ("notes.md", 3_412), ("outline.txt", 960)):
            (book / name).write_bytes(b"x" * size)
            os.utime(book / name, (WHEN, WHEN))
        for name in ("drafts", "images"):
            os.utime(book / name, (WHEN, WHEN))
        # The dialog reads the directory here, in its constructor.
        return FileDialog(title="Open file", label="~F~ile name", history_id="open_file", directory=book)
```

Esimerkki tekee oman hakemistonsa, jotta kuva on sama kaikkialla. Ohjelma nimeää todellisen:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` odotetaan tehtävästä, ei koskaan käsittelijän sisällä: käsittelijä käynnistää sen kutsulla
`self.spawn(open_file(app))` ([Dialog](dialog.md) kertoo miksi).

Mitä OK tekee, riippuu nimirivin sisällöstä, joka luetaan suhteessa luetteloituun hakemistoon:

- jokerimerkkilauseke (`*.txt`) luetteloi hakemiston sen läpi, ja valintaikkuna pysyy auki;
- hakemisto luetteloidaan, ja valintaikkuna pysyy auki;
- nimi olemassa olevassa hakemistossa sulkee valintaikkunan tällä polulla;
- kaikesta muusta ilmoitetaan, ja rivi on kirjoitettava uudelleen.

Se luettelo, jolla näppäimistö on, vie kohtansa nimiriville ja tietoruutuun kohdistimen liikkuessa. Koko polku
tallennetaan `history_id`-historiaan, joten rivin `▐↓▌` avaa alas aiemmin avatut tiedostot.

## Konstruktori

| Avainsana | Oletus | Mikä se on |
|---|---|---|
| `title` | `"Open file"` | Kehyksen otsikko. |
| `label` | `"~N~ame"` | Nimirivin nimi. |
| `history_id` | `""` | Historia, johon koko polku tallennetaan; rivin `▐↓▌` avaa sen alas. |
| `directory` | nykyinen | Ensimmäisenä luetteloitava hakemisto. |
| `wildcard` | `"*"` | Mitkä tiedostot luetteloidaan. |
| `hidden` | `False` | Luetteloidaanko pisteellä alkavat nimet. |
| `ok_text` | `"O~K~"` | OK-painikkeen teksti (*Avaa*, *Tallenna*). |
| `unlisted` | `None` | Paikka, jota tämä valintaikkuna ei voi luetteloida (toisen ohjelman asema): luettelot pysyvät tyhjinä, ja rivi hyväksytään sellaisena kuin se kirjoitettiin. |

Luonnin jälkeen `directory` ja `wildcard` ovat se, mitä luetteloidaan, ja `file_name()` on rivi koko polkuna.

## Näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Enter tai kaksoisnapsautus luettelossa | OK |
| Tab, Shift+Tab | Seuraava tai edellinen ohjausobjekti; tyhjä *Tiedostot*-luettelo ohitetaan |
| Left, Right | Edellinen tai seuraava ohjausobjekti, paitsi kun nimirivillä on näppäimistö |
| Down nimirivillä | Avaa sen historian alas |
| Kirjoittaminen luettelossa | Hakee siitä ([FileList](file-list.md)) |
| F1, Ohje | `Help`-komento sovelluksen käsiteltäväksi |

## Katso myös

- [`FileDialog` kirjastoviitteessä](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
