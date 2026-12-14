<!-- source: f2df04e013b9 -->
# FileDialog

O casetă de dialog întreagă pentru numirea unui fișier, tastat sau ales din directorul în care se află: `TFileDialog`
din DOS Navigator. Are o linie pentru nume cu istoric, un [FileList](file-list.md) cu directoare și unul cu fișiere,
un panou de informații și butoanele *OK*, *Anulare* și *Ajutor*. Rulați-o și răspunde cu calea completă sau cu `None`.

![Caseta de dialog pentru fișiere listând directorul unei cărți, cu cursorul pe „notes.md”](../../en/widgets/shots/file-dialog.svg)

## În marcaj

`FileDialog` este el însuși o componentă de marcaj, așa că o casetă de dialog de aceeași formă este un document derivat
din ea. Copiii săi își păstrează id-urile: `target` (câmpul [Field](field.md) pentru nume), `dirs` și `files`
(listele), `info` (panoul), precum și `pick`, `abandon` și `helper` (butoanele).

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

## În Python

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

Exemplul își creează propriul director, pentru ca imaginea să fie aceeași peste tot. Un program numește unul real:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` se așteaptă (await) dintr-un task, niciodată în interiorul unui handler: un handler o pornește cu
`self.spawn(open_file(app))` ([Dialog](dialog.md) explică de ce).

Ce face OK depinde de ce conține linia pentru nume, citită relativ la directorul listat:

- un șablon (`*.txt`) listează directorul prin el, iar caseta de dialog rămâne deschisă;
- un director este listat, iar caseta de dialog rămâne deschisă;
- un nume într-un director care există închide caseta de dialog cu acea cale;
- orice altceva este raportat, iar linia trebuie tastată din nou.

Lista care are tastatura își pune intrarea în linia pentru nume și în panoul de informații pe măsură ce cursorul se
mută. Calea completă este înregistrată în istoricul `history_id`, așa că butonul `▐↓▌` al liniei desfășoară fișierele
deschise anterior.

## Constructorul

| Cuvânt cheie | Implicit | Ce este |
|---|---|---|
| `title` | `"Open file"` | Titlul cadrului. |
| `label` | `"~N~ame"` | Cum se numește linia pentru nume. |
| `history_id` | `""` | Istoricul în care se înregistrează calea completă; butonul `▐↓▌` al liniei îl desfășoară. |
| `directory` | cel curent | Directorul listat mai întâi. |
| `wildcard` | `"*"` | Ce fișiere sunt listate. |
| `hidden` | `False` | Dacă numele care încep cu punct sunt listate. |
| `ok_text` | `"O~K~"` | Titlul butonului OK (*Deschide*, *Salvare*). |
| `unlisted` | `None` | Un loc pe care această casetă de dialog nu îl poate lista (unitatea altui program): listele rămân goale, iar linia primește răspuns așa cum a fost tastată. |

După construire, `directory` și `wildcard` sunt ceea ce se listează, iar `file_name()` este linia ca o cale completă.

## Taste

| Tastă | Ce face |
|---|---|
| Enter sau dublu clic într-o listă | OK |
| Tab, Shift+Tab | Controlul următor sau anterior; o listă *Fișiere* goală este sărită |
| Left, Right | Controlul anterior sau următor, cu excepția momentului în care linia pentru nume are tastatura |
| Down în linia pentru nume | Desfășoară istoricul ei |
| Tastare într-o listă | O caută ([FileList](file-list.md)) |
| F1, *Ajutor* | Comanda `Help`, pe care o tratează aplicația |

## Vedeți și

- [`FileDialog` în referința bibliotecii](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
