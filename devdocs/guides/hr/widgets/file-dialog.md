<!-- source: f2df04e013b9 -->
# FileDialog

Cijeli dijaloški okvir za imenovanje datoteke, upisane ili odabrane iz direktorija u kojem se nalazi: `TFileDialog`
DOS Navigatora. Sastoji se od retka za naziv s poviješću, jednog popisa [FileList](file-list.md) s direktorijima i
jednog s datotekama, okna s informacijama te gumba OK, Cancel i Help. Pokrenite ga i odgovorit će punom putanjom ili
s `None`.

![Datotečni dijaloški okvir koji prikazuje direktorij knjige, s pokazivačem na „notes.md“](../../en/widgets/shots/file-dialog.svg)

## U označavanju

`FileDialog` je i sam komponenta u označavanju, pa je dijaloški okvir istog oblika dokument izveden iz njega. Njegova
djeca zadržavaju svoje id-ove: `target` ([Field](field.md) za naziv), `dirs` i `files` (popisi), `info` (okno) te
`pick`, `abandon` i `helper` (gumbi).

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

## U Pythonu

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

Primjer stvara vlastiti direktorij kako bi slika svugdje bila ista. Program navodi stvarni:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` se čeka (await) iz zadatka, nikad unutar rukovatelja: rukovatelj ga pokreće s
`self.spawn(open_file(app))` ([Dialog](dialog.md) objašnjava zašto).

Što radi OK ovisi o tome što piše u retku za naziv, čitano relativno prema prikazanom direktoriju:

- zamjenski znak (`*.txt`) prikazuje direktorij kroz njega, a dijaloški okvir ostaje otvoren;
- direktorij se prikazuje, a dijaloški okvir ostaje otvoren;
- naziv u direktoriju koji postoji zatvara dijaloški okvir s tom putanjom;
- sve ostalo se prijavljuje, a redak treba ponovno upisati.

Koji god popis ima tipkovnicu, dok se pokazivač pomiče stavlja svoju stavku u redak za naziv i u okno s
informacijama. Puna putanja bilježi se u povijest `history_id`, pa `▐↓▌` retka spušta prije otvorene datoteke.

## Konstruktor

| Ključna riječ | Zadano | Što je |
|---|---|---|
| `title` | `"Open file"` | Naslov okvira. |
| `label` | `"~N~ame"` | Kako se zove redak za naziv. |
| `history_id` | `""` | Povijest u koju se bilježi puna putanja; `▐↓▌` retka spušta je. |
| `directory` | trenutačni | Direktorij koji se prvi prikazuje. |
| `wildcard` | `"*"` | Koje se datoteke prikazuju. |
| `hidden` | `False` | Prikazuju li se nazivi koji počinju točkom. |
| `ok_text` | `"O~K~"` | Natpis gumba OK (*Otvori*, *Spremi*). |
| `unlisted` | `None` | Mjesto koje ovaj dijaloški okvir ne može prikazati (pogon drugog programa): popisi ostaju prazni, a na redak se odgovara onako kako je upisan. |

Nakon konstrukcije, `directory` i `wildcard` su ono što se prikazuje, a `file_name()` je redak kao puna putanja.

## Tipke

| Tipka | Što radi |
|---|---|
| Enter ili dvoklik na popisu | OK |
| Tab, Shift+Tab | Sljedeća ili prethodna kontrola; prazan popis *Datoteke* se preskače |
| Left, Right | Prethodna ili sljedeća kontrola, osim dok redak za naziv ima tipkovnicu |
| Down u retku za naziv | Spušta njegovu povijest |
| Tipkanje na popisu | Pretražuje ga ([FileList](file-list.md)) |
| F1, Help | Naredba `Help`, koju obrađuje aplikacija |

## Vidi također

- [`FileDialog` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
