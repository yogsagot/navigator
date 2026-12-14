<!-- source: f2df04e013b9 -->
# FileDialog

Terve dialoogiaken faili nimetamiseks, trükituna või valituna kataloogist, milles see asub: DOS Navigatori
`TFileDialog`. Selles on ajalooga nimerida, [FileList](file-list.md) kataloogidest ja teine failidest, infopaan ning
nupud OK, *Loobu* ja *Abi*. Käivitage see ja see vastab täieliku teega või väärtusega `None`.

![Failidialoog raamatu kataloogi loendiga, kursor failil „notes.md“](../../en/widgets/shots/file-dialog.svg)

## Märgistuses

`FileDialog` on ise märgistuskomponent, nii et sama kujuga dialoog on dokument, mis sellest tuletatakse. Selle lapsed
säilitavad oma id-d: `target` (nime [Field](field.md)), `dirs` ja `files` (loendid), `info` (paan) ning `pick`,
`abandon` ja `helper` (nupud).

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

## Pythonis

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

Näide teeb endale oma kataloogi, et pilt oleks igal pool sama. Programm nimetab päris kataloogi:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute`'i oodatakse ülesandest, mitte kunagi käsitleja sees: käsitleja käivitab selle väljakutsega
`self.spawn(open_file(app))` ([Dialog](dialog.md) selgitab, miks).

Mida OK teeb, sõltub sellest, mida nimerida ütleb, loetuna loetletud kataloogi suhtes:

- metamärgimuster (`*.txt`) loetleb kataloogi selle kaudu ja dialoog jääb avatuks;
- kataloog loetletakse ja dialoog jääb avatuks;
- olemasolevas kataloogis olev nimi sulgeb dialoogi selle teega;
- kõigest muust teatatakse ja rida tuleb uuesti trükkida.

See loend, millel on klaviatuur, paneb kursori liikudes oma kirje nimeritta ja infopaani. Täielik tee salvestatakse
ajalukku `history_id`, nii et rea `▐↓▌` avab varem avatud failid.

## Konstruktor

| Võtmesõna | Vaikimisi | Mis see on |
|---|---|---|
| `title` | `"Open file"` | Raami pealkiri. |
| `label` | `"~N~ame"` | Nimerea nimi. |
| `history_id` | `""` | Ajalugu, kuhu täielik tee salvestatakse; rea `▐↓▌` avab selle. |
| `directory` | praegune | Esimesena loetletav kataloog. |
| `wildcard` | `"*"` | Millised failid loetletakse. |
| `hidden` | `False` | Kas punktiga algavad nimed loetletakse. |
| `ok_text` | `"O~K~"` | Nupu OK pealdis (*Ava*, *Salvesta*). |
| `unlisted` | `None` | Koht, mida see dialoog loetleda ei saa (teise programmi seade): loendid jäävad tühjaks ja rida võetakse vastusena nii, nagu see on trükitud. |

Pärast konstrueerimist on `directory` ja `wildcard` see, mida loetletakse, ning `file_name()` on rida täieliku teena.

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Enter või topeltklõps loendis | OK |
| Tab, Shift+Tab | Järgmine või eelmine juhtelement; tühi loend *Failid* jäetakse vahele |
| Left, Right | Eelmine või järgmine juhtelement, välja arvatud siis, kui klaviatuur on nimereal |
| Down nimereal | Avab selle ajaloo |
| Trükkimine loendis | Otsib selles ([FileList](file-list.md)) |
| F1, *Abi* | Käsk `Help`, mida käsitleb rakendus |

## Vaata ka

- [`FileDialog` teegi teatmikus](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
