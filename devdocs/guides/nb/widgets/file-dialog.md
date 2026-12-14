<!-- source: f2df04e013b9 -->
# FileDialog

En hel dialogboks for å angi en fil, skrevet inn eller valgt fra katalogen den ligger i: DOS Navigators `TFileDialog`. Den består av en navnelinje med historikk, en [FileList](file-list.md) med kataloger og en med filer, et informasjonsfelt, og OK, Avbryt og Hjelp. Kjør den, og den svarer med den fullstendige stien, eller `None`.

![Fildialogboksen som viser katalogen til en bok, med markøren på «notes.md»](../../en/widgets/shots/file-dialog.svg)

## I markering

`FileDialog` er selv en markeringskomponent, så en dialogboks med samme form er et dokument som arver fra den. Barna beholder sine id-er: `target` (navne-[Field](field.md)), `dirs` og `files` (listene), `info` (informasjonsfeltet), og `pick`, `abandon` og `helper` (knappene).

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

Eksemplet lager en egen katalog, slik at bildet blir det samme overalt. Et program angir en ekte katalog:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` ventes på (await) fra en oppgave, aldri inne i en behandler: en behandler starter den med `self.spawn(open_file(app))` ([Dialog](dialog.md) forklarer hvorfor).

Hva OK gjør, avhenger av hva navnelinjen sier, lest relativt til katalogen som vises:

- et jokertegnmønster (`*.txt`) viser katalogen gjennom det, og dialogboksen blir stående;
- en katalog vises, og dialogboksen blir stående;
- et navn i en katalog som finnes, lukker dialogboksen med den stien;
- alt annet rapporteres, og linjen må skrives inn på nytt.

Den listen som har tastaturet, setter oppføringen sin i navnelinjen og informasjonsfeltet mens markøren flytter seg. Den fullstendige stien registreres i historikken `history_id`, så linjens `▐↓▌` folder ut filene som er åpnet før.

## Konstruktør

| Nøkkelord | Standard | Hva det er |
|---|---|---|
| `title` | `"Open file"` | Rammens tittel. |
| `label` | `"~N~ame"` | Hva navnelinjen heter. |
| `history_id` | `""` | Historikken den fullstendige stien registreres i; linjens `▐↓▌` folder den ut. |
| `directory` | den gjeldende | Katalogen som vises først. |
| `wildcard` | `"*"` | Hvilke filer som vises. |
| `hidden` | `False` | Om navn som begynner med punktum, vises. |
| `ok_text` | `"O~K~"` | Teksten på OK-knappen (*Åpne*, *Lagre*). |
| `unlisted` | `None` | Et sted denne dialogboksen ikke kan vise (et annet programs stasjon): listene forblir tomme, og linjen besvares slik den er skrevet. |

Etter konstruksjonen er `directory` og `wildcard` det som vises, og `file_name()` er linjen som fullstendig sti.

## Taster

| Tast | Hva den gjør |
|---|---|
| Enter, eller et dobbeltklikk i en liste | OK |
| Tab, Shift+Tab | Neste eller forrige kontroll; en tom *Filer*-liste hoppes over |
| Left, Right | Forrige eller neste kontroll, unntatt mens navnelinjen har tastaturet |
| Down i navnelinjen | Fold ut historikken |
| Skriving i en liste | Søk i den ([FileList](file-list.md)) |
| F1, Hjelp | Kommandoen `Help`, som programmet håndterer |

## Se også

- [`FileDialog` i bibliotekreferansen](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
