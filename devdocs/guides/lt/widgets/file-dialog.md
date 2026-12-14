<!-- source: f2df04e013b9 -->
# FileDialog

Visas dialogo langas failui pavadinti – įrašant vardą arba pasirenkant jį iš katalogo, kuriame failas yra: DOS
Navigator `TFileDialog`. Jį sudaro vardo eilutė su istorija, katalogų ir failų
[FileList](file-list.md) sąrašai, informacijos sritis bei mygtukai OK, Atšaukti ir Pagalba. Paleiskite jį, ir jis grąžins
visą kelią arba `None`.

![Failų dialogo langas, rodantis knygos katalogą, žymeklis ties „notes.md“](../../en/widgets/shots/file-dialog.svg)

## Žymėjime

`FileDialog` pats yra žymėjimo komponentas, todėl tokios pat formos dialogo langas yra dokumentas, kuris iš jo
paveldi. Jo vaikai išlaiko savo id: `target` (vardo [Field](field.md)), `dirs` ir `files` (sąrašai), `info`
(sritis) bei `pick`, `abandon` ir `helper` (mygtukai).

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

## Python kalba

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

Pavyzdys susikuria savo katalogą, kad paveikslėlis visur būtų toks pat. Programa nurodo tikrą katalogą:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` laukiama (await) iš užduoties, niekada ne apdorojimo funkcijos viduje: apdorojimo funkcija ją paleidžia su
`self.spawn(open_file(app))` (kodėl – paaiškina [Dialog](dialog.md)).

Ką daro OK, priklauso nuo to, kas parašyta vardo eilutėje, skaitant ją santykinai su rodomu katalogu:

- pakaitos šablonas (`*.txt`) parodo katalogą pagal jį, ir dialogo langas lieka atvertas;
- katalogas parodomas, ir dialogo langas lieka atvertas;
- vardas esančiame kataloge uždaro dialogo langą su tuo keliu;
- apie bet ką kita pranešama, ir eilutę reikia įvesti iš naujo.

Kuris sąrašas turi klaviatūrą, tas, judant žymekliui, įrašo savo įrašą į vardo eilutę ir informacijos sritį. Visas
kelias įrašomas į `history_id` istoriją, todėl eilutės `▐↓▌` išskleidžia anksčiau atvertus failus.

## Konstruktorius

| Raktinis žodis | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `title` | `"Open file"` | Rėmelio pavadinimas. |
| `label` | `"~N~ame"` | Kaip vadinama vardo eilutė. |
| `history_id` | `""` | Istorija, į kurią įrašomas visas kelias; eilutės `▐↓▌` ją išskleidžia. |
| `directory` | dabartinis | Katalogas, rodomas pirmiausia. |
| `wildcard` | `"*"` | Kurie failai rodomi. |
| `hidden` | `False` | Ar rodomi taško prasidedantys vardai. |
| `ok_text` | `"O~K~"` | Mygtuko OK antraštė (*Atverti*, *Įrašyti*). |
| `unlisted` | `None` | Vieta, kurios šis dialogo langas negali parodyti (kitos programos diskas): sąrašai lieka tušti, o eilutė priimama taip, kaip įvesta. |

Po sukūrimo `directory` ir `wildcard` yra tai, kas rodoma, o `file_name()` – eilutė kaip visas kelias.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Enter arba dvigubas spustelėjimas sąraše | OK |
| Tab, Shift+Tab | Kitas arba ankstesnis valdymo elementas; tuščias sąrašas *Failai* praleidžiamas |
| Left, Right | Ankstesnis arba kitas valdymo elementas, išskyrus kai klaviatūrą turi vardo eilutė |
| Down vardo eilutėje | Išskleidžia jos istoriją |
| Rašymas sąraše | Ieško jame ([FileList](file-list.md)) |
| F1, Pagalba | Komanda `Help`, kurią apdoroja programa |

## Taip pat žr.

- [`FileDialog` bibliotekos žinyne](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
