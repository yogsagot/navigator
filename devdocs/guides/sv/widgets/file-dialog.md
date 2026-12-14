<!-- source: f2df04e013b9 -->
# FileDialog

En hel dialogruta för att namnge en fil, inskriven eller vald ur katalogen den ligger i: DOS Navigators
`TFileDialog`. Den består av en namnrad med historik, en [FileList](file-list.md) med kataloger och en med filer, en
informationsruta, samt OK, Avbryt och Hjälp. Kör den så svarar den med den fullständiga sökvägen, eller `None`.

![Fildialogrutan som listar en boks katalog, med markören på ”notes.md”](../../en/widgets/shots/file-dialog.svg)

## I märkspråket

`FileDialog` är själv en märkspråkskomponent, så en dialogruta med samma form är ett dokument som härleds från den.
Dess barn behåller sina id:n: `target` (namnets [Field](field.md)), `dirs` och `files` (listorna), `info` (rutan)
och `pick`, `abandon` och `helper` (knapparna).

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

Exemplet skapar en egen katalog så att bilden blir densamma överallt. Ett program anger en verklig:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` inväntas från en uppgift, aldrig inuti en hanterare: en hanterare startar den med
`self.spawn(open_file(app))` ([Dialog](dialog.md) förklarar varför).

Vad OK gör beror på vad namnraden säger, läst relativt den listade katalogen:

- ett jokertecken (`*.txt`) listar katalogen genom det, och dialogrutan står kvar;
- en katalog listas, och dialogrutan står kvar;
- ett namn i en katalog som finns stänger dialogrutan med den sökvägen;
- allt annat rapporteras, och raden ska skrivas in igen.

Den lista som har tangentbordet lägger sin post i namnraden och informationsrutan medan markören flyttar. Den
fullständiga sökvägen sparas i historiken `history_id`, så radens `▐↓▌` fäller ut de filer som öppnats tidigare.

## Konstruktor

| Nyckelord | Standard | Vad det är |
|---|---|---|
| `title` | `"Open file"` | Ramens titel. |
| `label` | `"~N~ame"` | Vad namnraden heter. |
| `history_id` | `""` | Historiken som den fullständiga sökvägen sparas i; radens `▐↓▌` fäller ut den. |
| `directory` | den aktuella | Katalogen som listas först. |
| `wildcard` | `"*"` | Vilka filer som listas. |
| `hidden` | `False` | Om namn som börjar med en punkt listas. |
| `ok_text` | `"O~K~"` | OK-knappens rubrik (*Öppna*, *Spara*). |
| `unlisted` | `None` | En plats som dialogrutan inte kan lista (ett annat programs enhet): listorna förblir tomma, och raden besvaras som den är inskriven. |

Efter konstruktionen är `directory` och `wildcard` det som listas, och `file_name()` är raden som fullständig
sökväg.

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Enter, eller ett dubbelklick i en lista | OK |
| Tab, Shift+Tab | Nästa eller föregående kontroll; en tom *Filer*-lista hoppas över |
| Left, Right | Föregående eller nästa kontroll, utom medan namnraden har tangentbordet |
| Down i namnraden | Fäll ut dess historik |
| Skriva i en lista | Sök i den ([FileList](file-list.md)) |
| F1, Hjälp | Kommandot `Help`, för programmet att hantera |

## Se även

- [`FileDialog` i biblioteksreferensen](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
