<!-- source: f2df04e013b9 -->
# FileDialog

Een volledig dialoogvenster om een bestand te benoemen, getypt of gekozen uit de map waarin het staat: de
`TFileDialog` van DOS Navigator. Het bestaat uit een naamregel met een geschiedenis, een [FileList](file-list.md) van
mappen en een van bestanden, een informatievak, en OK, Annuleren en Help. Voer het uit en het antwoordt met het
volledige pad, of `None`.

![Het bestandsdialoogvenster met de map van een boek, de cursor op "notes.md"](../../en/widgets/shots/file-dialog.svg)

## In opmaak

`FileDialog` is zelf een opmaakcomponent, dus een dialoogvenster van dezelfde vorm is een document dat ervan afleidt.
Zijn kinderen houden hun id's: `target` (het naam-[Field](field.md)), `dirs` en `files` (de lijsten), `info` (het
vak), en `pick`, `abandon` en `helper` (de knoppen).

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

## In Python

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

Het voorbeeld maakt een eigen map, zodat de afbeelding overal hetzelfde is. Een programma noemt een echte:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` wordt vanuit een taak afgewacht, nooit binnen een handler: een handler start het met
`self.spawn(open_file(app))` ([Dialog](dialog.md) legt uit waarom).

Wat OK doet hangt af van wat de naamregel zegt, gelezen ten opzichte van de getoonde map:

- een jokerteken (`*.txt`) toont de map daardoor gefilterd, en het dialoogvenster blijft open;
- een map wordt getoond, en het dialoogvenster blijft open;
- een naam in een bestaande map sluit het dialoogvenster met dat pad;
- al het andere wordt gemeld, en de regel moet opnieuw worden getypt.

Welke lijst ook het toetsenbord heeft, zet haar item in de naamregel en het informatievak terwijl de cursor beweegt.
Het volledige pad wordt vastgelegd in de geschiedenis `history_id`, zodat de `▐↓▌` van de regel de eerder geopende
bestanden openklapt.

## Constructor

| Keyword | Standaard | Wat het is |
|---|---|---|
| `title` | `"Open file"` | De titel van het kader. |
| `label` | `"~N~ame"` | Hoe de naamregel heet. |
| `history_id` | `""` | De geschiedenis waarin het volledige pad wordt vastgelegd; de `▐↓▌` van de regel klapt haar open. |
| `directory` | de huidige | De map die eerst wordt getoond. |
| `wildcard` | `"*"` | Welke bestanden worden getoond. |
| `hidden` | `False` | Of namen die met een punt beginnen worden getoond. |
| `ok_text` | `"O~K~"` | Het opschrift van de OK-knop (*Openen*, *Opslaan*). |
| `unlisted` | `None` | Een plaats die dit dialoogvenster niet kan tonen (het station van een ander programma): de lijsten blijven leeg, en de regel wordt beantwoord zoals getypt. |

Na de constructie zijn `directory` en `wildcard` wat getoond wordt, en is `file_name()` de regel als volledig pad.

## Toetsen

| Toets | Wat het doet |
|---|---|
| Enter, of een dubbelklik in een lijst | OK |
| Tab, Shift+Tab | Het volgende of vorige besturingselement; een lege lijst *Bestanden* wordt overgeslagen |
| Left, Right | Het vorige of volgende besturingselement, behalve terwijl de naamregel het toetsenbord heeft |
| Down in de naamregel | Klapt de geschiedenis ervan open |
| Typen in een lijst | Zoekt erin ([FileList](file-list.md)) |
| F1, Help | De opdracht `Help`, door de applicatie af te handelen |

## Zie ook

- [`FileDialog` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
