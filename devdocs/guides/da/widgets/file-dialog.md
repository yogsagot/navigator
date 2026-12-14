<!-- source: f2df04e013b9 -->
# FileDialog

En hel dialogboks til at navngive en fil, skrevet eller valgt fra den mappe, den ligger i: DOS Navigators
`TFileDialog`. Den består af en navnelinje med historik, en [FileList](file-list.md) med mapper og en med filer, en
inforude samt OK, Annuller og Hjælp. Kør den, og den svarer med den fulde sti eller `None`.

![Fildialogboksen med en bogs mappe, markøren på "notes.md"](../../en/widgets/shots/file-dialog.svg)

## I markup

`FileDialog` er selv en markup-komponent, så en dialogboks med samme form er et dokument, der afledes af den. Dens
børn beholder deres id'er: `target` (navnets [Field](field.md)), `dirs` og `files` (listerne), `info` (ruden) og
`pick`, `abandon` og `helper` (knapperne).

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

## I Python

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

Eksemplet laver sin egen mappe, så billedet er det samme overalt. Et program angiver en rigtig:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` afventes fra en opgave, aldrig inde i en handler: en handler starter den med `self.spawn(open_file(app))`
([Dialog](dialog.md) forklarer hvorfor).

Hvad OK gør, afhænger af, hvad navnelinjen siger, læst i forhold til den viste mappe:

- et jokertegn (`*.txt`) viser mappen gennem det, og dialogboksen bliver stående;
- en mappe vises, og dialogboksen bliver stående;
- et navn i en mappe, der findes, lukker dialogboksen med den sti;
- alt andet meldes, og linjen skal skrives igen.

Den liste, der har tastaturet, sætter sin post ind i navnelinjen og inforuden, mens markøren flytter sig. Den fulde
sti gemmes i historikken `history_id`, så linjens `▐↓▌` folder de filer ud, der er åbnet før.

## Konstruktør

| Nøgleord | Standard | Hvad det er |
|---|---|---|
| `title` | `"Open file"` | Rammens titel. |
| `label` | `"~N~ame"` | Hvad navnelinjen hedder. |
| `history_id` | `""` | Historikken, den fulde sti gemmes i; linjens `▐↓▌` folder den ud. |
| `directory` | den aktuelle | Den mappe, der vises først. |
| `wildcard` | `"*"` | Hvilke filer der vises. |
| `hidden` | `False` | Om navne, der begynder med et punktum, vises. |
| `ok_text` | `"O~K~"` | OK-knappens tekst (*Åbn*, *Gem*). |
| `unlisted` | `None` | Et sted, som denne dialogboks ikke kan vise (et andet programs drev): listerne forbliver tomme, og linjen besvares, som den er skrevet. |

Efter konstruktionen er `directory` og `wildcard` det, der vises, og `file_name()` er linjen som fuld sti.

## Taster

| Tast | Hvad den gør |
|---|---|
| Enter, eller et dobbeltklik i en liste | OK |
| Tab, Shift+Tab | Det næste eller forrige kontrolelement; en tom liste *Filer* springes over |
| Left, Right | Det forrige eller næste kontrolelement, undtagen mens navnelinjen har tastaturet |
| Down i navnelinjen | Fold dens historik ud |
| Skrivning i en liste | Søg i den ([FileList](file-list.md)) |
| F1, Hjælp | Kommandoen `Help`, som applikationen skal håndtere |

## Se også

- [`FileDialog` i biblioteksreferencen](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
