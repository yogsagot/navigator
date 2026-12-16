<!-- source: f2df04e013b9 -->
# FileDialog

Vasals dialogs faila nūsaukšonai, īraksteitam voi izvālātam nu direktorejis, kurā jis ir: DOS Navigator `TFileDialog`. Tymā ir vuorda rinda ar vāsturi, [FileList](file-list.md) ar direktorejom i vēl vīns ar failim, informacejis rūts i pogys OK, Atceļt i Paleigs. Paleidit jū, i jis atbiļd ar pylnū ceļu voi ar `None`.

![Failu dialogs, kas saroksta gruomotys direktoreju, kursors iz „notes.md”](../../en/widgets/shots/file-dialog.svg)

## Īzeimēšonā

`FileDialog` pats ir īzeimēšonys komponents, tuodēļ taidys pošys formys dialogs ir dokuments, kas nu juo atvasynuots. Juo bārni patur sovus id: `target` (vuorda [Field](field.md)), `dirs` i `files` (saroksti), `info` (rūts) i `pick`, `abandon` i `helper` (pogys).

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

Pīmārs taisa sovu direktoreju, kab attāls vysur byutu vīnaids. Programa nūsauc eistu:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` gaida nu uzdavuma, nikod apstruoduotuojā: apstruoduotuojs jū paleid ar `self.spawn(open_file(app))` ([Dialog](dialog.md) izskaidroj, kuo dēļ).

Kū dora OK, ir atkareigs nu tuo, kū soka vuorda rinda, laseita attīcejumā pret saroksteitū direktoreju:

- aizvītuotuojzeime (`*.txt`) saroksta direktoreju cauri jai, i dialogs palīk attaiseits;
- direktoreja teik saroksteita, i dialogs palīk attaiseits;
- vuords direktorejā, kura eksistej, aiztaisa dialogu ar itū ceļu;
- par vysu cytu teik ziņuots, i rinda juorroksta vēļreiz.

Tys saroksts, kuram ir tastatura, līk sovu īrokstu vuorda rindā i informacejis rūtī, kod kursors puorsavītoj. Pylnais ceļš teik īraksteits vāsturē `history_id`, tuodēļ rindys `▐↓▌` izmat agruok attaiseitūs failus.

## Konstruktors

| Atslāgvuords | Nūklusiejums | Kas tys ir |
|---|---|---|
| `title` | `"Open file"` | Rūmeiša viersroksts. |
| `label` | `"~N~ame"` | Kai sauc vuorda rindu. |
| `history_id` | `""` | Vāsture, kurā teik īraksteits pylnais ceļš; rindys `▐↓▌` jū izmat. |
| `directory` | tagadejuo | Direktoreja, kas teik saroksteita pyrmuo. |
| `wildcard` | `"*"` | Kuri faili teik saroksteiti. |
| `hidden` | `False` | Voi teik saroksteiti vuordi, kas suokās ar punktu. |
| `ok_text` | `"O~K~"` | Pogys OK paraksts (*Attaiseit*, *Saglobuot*). |
| `unlisted` | `None` | Vīta, kuru itys dialogs navar saroksteit (cytys programys disks): saroksti palīk tukši, i rinda teik atbiļdāta taida, kai īraksteita. |

Piec izveidis `directory` i `wildcard` ir tys, kas teik saroksteits, i `file_name()` ir rinda kai pylns ceļš.

## Tausteni

| Tausteņs | Kū dora |
|---|---|
| Enter, voi dubultklikšķs sarokstā | OK |
| Tab, Shift+Tab | Nuokamuo voi īprīkšejuo vadeikla; tukšs saroksts *Faili* teik izlaists |
| Left, Right | Īprīkšejuo voi nuokamuo vadeikla, izjamūt laiku, kod tastatura ir vuorda rindai |
| Down vuorda rindā | Izmest juos vāsturi |
| Raksteišona sarokstā | Meklēt tymā ([FileList](file-list.md)) |
| F1, Paleigs | Komanda `Help`, kū apstruoduoj lītuotne |

## Verīs ari

- [`FileDialog` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
