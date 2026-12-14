<!-- source: f2df04e013b9 -->
# FileDialog

Vesels dialogs faila nosaukšanai -- ierakstot vai izvēloties no direktorijas, kurā tas ir: DOS Navigator
`TFileDialog`. Tajā ir nosaukuma rinda ar vēsturi, viens [FileList](file-list.md) ar direktorijām un viens ar
failiem, informācijas rūts un pogas OK, Atcelt un Palīdzība. Palaidiet to, un tas atbild ar pilnu ceļu vai `None`.

![Failu dialogs, kas rāda grāmatas direktoriju, kursors uz "notes.md"](../../en/widgets/shots/file-dialog.svg)

## Iezīmēšanā

`FileDialog` pats ir iezīmēšanas komponents, tāpēc tādas pašas formas dialogs ir dokuments, kas atvasināts no tā.
Tā bērni saglabā savus id: `target` (nosaukuma [Field](field.md)), `dirs` un `files` (saraksti), `info` (rūts) un
`pick`, `abandon` un `helper` (pogas).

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

## Python kodā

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

Piemērs izveido pats savu direktoriju, lai attēls visur būtu vienāds. Programma norāda īstu direktoriju:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` tiek gaidīts no uzdevuma, nekad ne apstrādātājā: apstrādātājs to sāk ar `self.spawn(open_file(app))`
([Dialog](dialog.md) paskaidro, kāpēc).

Ko dara OK, ir atkarīgs no tā, kas rakstīts nosaukuma rindā, lasot to attiecībā pret parādīto direktoriju:

- aizstājējzīmju maska (`*.txt`) parāda direktoriju caur to, un dialogs paliek atvērts;
- direktorija tiek parādīta, un dialogs paliek atvērts;
- nosaukums direktorijā, kas eksistē, aizver dialogu ar šo ceļu;
- par visu citu tiek ziņots, un rinda jāieraksta vēlreiz.

Tas saraksts, kuram ir tastatūra, kursoram pārvietojoties ieliek savu ierakstu nosaukuma rindā un informācijas rūtī.
Pilnais ceļš tiek ierakstīts `history_id` vēsturē, tāpēc rindas `▐↓▌` nolaiž iepriekš atvērtos failus.

## Konstruktors

| Atslēgvārds | Noklusējums | Kas tas ir |
|---|---|---|
| `title` | `"Open file"` | Rāmja virsraksts. |
| `label` | `"~N~ame"` | Kā sauc nosaukuma rindu. |
| `history_id` | `""` | Vēsture, kurā ieraksta pilno ceļu; rindas `▐↓▌` to nolaiž. |
| `directory` | pašreizējā | Direktorija, ko parāda vispirms. |
| `wildcard` | `"*"` | Kurus failus parāda. |
| `hidden` | `False` | Vai parāda nosaukumus, kas sākas ar punktu. |
| `ok_text` | `"O~K~"` | Pogas OK uzraksts (*Atvērt*, *Saglabāt*). |
| `unlisted` | `None` | Vieta, ko šis dialogs nevar parādīt (citas programmas disks): saraksti paliek tukši, un rinda tiek atbildēta, kā ierakstīta. |

Pēc izveides `directory` un `wildcard` ir tas, kas tiek parādīts, un `file_name()` ir rinda kā pilns ceļš.

## Taustiņi

| Taustiņš | Ko tas dara |
|---|---|
| Enter vai dubultklikšķis sarakstā | OK |
| Tab, Shift+Tab | Nākamā vai iepriekšējā vadīkla; tukšs saraksts *Faili* tiek izlaists |
| Left, Right | Iepriekšējā vai nākamā vadīkla, izņemot, kamēr tastatūra ir nosaukuma rindai |
| Down nosaukuma rindā | Nolaiž tās vēsturi |
| Rakstīšana sarakstā | Meklē tajā ([FileList](file-list.md)) |
| F1, Palīdzība | Komanda `Help`, ko apstrādā lietotne |

## Skatīt arī

- [`FileDialog` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
