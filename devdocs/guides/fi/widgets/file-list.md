<!-- source: cef12f25ee01 -->
# FileList

Yksi tiedostovalintaikkunan luetteloista, sen tiedostot tai sen hakemistot: DOS Navigatorin `TFileList` ja
`TDirectoryList`. Se on [ListViewer](list-viewer.md), jossa on `FileItem`-tietueita; hakemiston nimi päättyy
`/`-merkkiin, ja kirjoittaminen hakee siitä. Sen viereen tulee `FileInfoPane`, tiedostovalintaikkunan luetteloiden
alla olevat kaksi riviä, jotka kertovat, missä luettelot ovat ja minkä kohdalla kohdistin on.

![Hakemistot ja tiedostot kahdessa luettelossa, niiden alla tietoruutu, joka kuvaa tiedostoa "notes.md"](../../en/widgets/shots/file-list.svg)

## Merkintäkielellä

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileList
from navml.widgets.dialog.label import Label

#: Pick a file from one directory.
PickDialog(Dialog):
    modal_width: 50
    modal_height: 16
    title: "Pick a file"

    Label:
        x: 2
        y: 2
        width: dirs.width
        text: "~D~irectories"
        link: dirs

    FileList:
        id: dirs
        framed: False
        x: 3
        y: 3
        width: 14
        height: 6

    Label:
        x: 19
        y: 2
        width: files.width
        text: "~F~iles"
        link: files

    FileList:
        id: files
        framed: False
        x: 20
        y: 3
        height: 6
        anchors:
            right: 3

    FileInfoPane:
        id: info
        y: 9
        height: 2
        anchors:
            left: 1
            right: 1
```

Luettelot täytetään Pythonista `show(items)`-metodilla, joka luettelee ylhäältä ja aloittaa haun alusta. Enter tai
kaksoisnapsautus lähettää `ChosenEvent`-tapahtuman kohteen kanssa, ja se saapuu Python-puolelle nimillä
`on_files_chosen` ja `on_dirs_chosen`. Ruutu seuraa sitä, minkä ohjelma panee sen `item`-ominaisuuteen.
[FileDialog](file-dialog.md) on kaikki tämä valmiiksi kytkettynä.

## Pythonilla

<!-- shot: 54x18 -->
```python
import time

from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileItem, FileList
from navml.widgets.dialog.label import Label

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> Dialog:
    dialog = Dialog(title="Pick a file", modal_width=50, modal_height=16)
    dirs = FileList(parent=dialog, x=3, y=3, width=14, height=6, framed=False)
    files = FileList(parent=dialog, x=20, y=3, width=27, height=6, framed=False)
    Label(parent=dialog, x=2, y=2, width=14, text="~D~irectories", link=dirs)
    Label(parent=dialog, x=19, y=2, width=27, text="~F~iles", link=files)
    info = FileInfoPane(parent=dialog, x=1, y=9, width=48, height=2)

    dirs.show([FileItem("..", True, 0, WHEN), FileItem("drafts", True, 0, WHEN), FileItem("images", True, 0, WHEN)])
    files.show([
        FileItem("chapter-1.md", False, 18_204, WHEN),
        FileItem("chapter-2.md", False, 21_977, WHEN),
        FileItem("notes.md", False, 3_412, WHEN),
        FileItem("outline.txt", False, 960, WHEN),
    ])
    files.cursor = 2
    info.path = "/home/ann/book/*"
    info.item = files.selected
    return dialog
```

Ohjelma lukee yleensä todellisen hakemiston `scan(directory, wildcard, hidden)`-funktiolla, joka palauttaa
molemmat puoliskot: jokerimerkkiä vastaavat tiedostot nimen mukaan ja hakemistot `..` ensimmäisenä. Se odottaa
levyä, joten lue se säikeessä, kuten `FileDialog` tekee
[`Background`](../../../reference/navml/background.md#background)-luokan kautta:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Ominaisuudet

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `items` | `[]` | Luetellut `FileItem`-kohteet; täytä se `show()`-metodilla. |
| `search` | `""` | Mitä luettelosta on haettu kirjoittamalla. |
| `framed`, `cursor`, `page_keys` | | Kuten [ListViewer](list-viewer.md)-widgetissä. |

`FileItem(name, is_dir, size=0, mtime=0.0)` on se, mitä luettelo sisältää ja ruutu näyttää.

`FileInfoPane`:

| Ominaisuus | Oletus | Mikä se on |
|---|---|---|
| `path` | `""` | Ensimmäinen rivi: lueteltu hakemisto ja jokerimerkki. |
| `item` | `None` | Toisella rivillä kuvattu kohde: nimi, koko tai *Hakemisto*, päivämäärä. |
| `name_width` | `12` | Nimisarakkeen leveys: pisin lueteltu nimi, vähintään kaksitoista. |

Sen, miten ruutu kirjoittaa päivämäärän, ratkaisee `FileInfoPane.stamp`, sekuntien funktio (`DD-MM-YY HH:MM`,
ellei sovellus korvaa sitä luokassa).

## Tapahtumat ja näppäimet

| Näppäin | Mitä se tekee |
|---|---|
| Kirjoittaminen | Siirtyy ensimmäiseen kohteeseen, joka alkaa niin, kirjainkoosta riippumatta; kirjain, jolla mikään ei ala, ohitetaan |
| Backspace | Peruu viimeisen haetun kirjaimen |
| Up, Down, PgUp, PgDn, Home, End | Siirtyy, kuten luettelossa, ja aloittaa haun alusta |
| Enter, kaksoisnapsautus | Lähettää `ChosenEvent(item)` (`on_chosen` tai `on_<id>_chosen` vanhemmassa) |

## Katso myös

- [`FileList` kirjastoviitteessä](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md)
