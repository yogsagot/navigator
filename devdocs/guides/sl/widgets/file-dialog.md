<!-- source: f2df04e013b9 -->
# FileDialog

Celotno pogovorno okno za poimenovanje datoteke, vtipkane ali izbrane iz imenika, v katerem je: `TFileDialog` iz DOS
Navigatorja. Sestavljajo ga vrstica za ime z zgodovino, [FileList](file-list.md) imenikov in še en seznam datotek,
podokno s podatki ter gumbi OK, Prekliči in Pomoč. Zaženite ga in odgovori s polno potjo ali z `None`.

![Pogovorno okno za datoteke s seznamom imenika knjige, kazalec na „notes.md“](../../en/widgets/shots/file-dialog.svg)

## V oznakah

`FileDialog` je sam komponenta v oznakah, zato je pogovorno okno enake oblike dokument, ki izhaja iz njega. Njegovi
otroci obdržijo svoje id-je: `target` (polje [Field](field.md) za ime), `dirs` in `files` (seznama), `info` (podokno)
ter `pick`, `abandon` in `helper` (gumbi).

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

## V Pythonu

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

Primer naredi svoj lasten imenik, da je slika povsod enaka. Program navede resničnega:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` se čaka (await) iz opravila, nikoli znotraj obravnavalnika: obravnavalnik ga zažene s
`self.spawn(open_file(app))` ([Dialog](dialog.md) pojasni zakaj).

Kaj naredi OK, je odvisno od tega, kar piše v vrstici za ime, prebrano relativno glede na prikazani imenik:

- nadomestni znak (`*.txt`) prikaže imenik skozi ta filter in pogovorno okno ostane odprto;
- imenik se prikaže in pogovorno okno ostane odprto;
- ime v imeniku, ki obstaja, zapre pogovorno okno s to potjo;
- vse drugo se javi kot napaka in vrstico je treba vtipkati znova.

Tisti seznam, ki ima tipkovnico, ob premikanju kazalca vpisuje svoj vnos v vrstico za ime in v podokno s podatki.
Polna pot se zapiše v zgodovino `history_id`, zato `▐↓▌` vrstice spusti prej odprte datoteke.

## Konstruktor

| Ključna beseda | Privzeto | Kaj je |
|---|---|---|
| `title` | `"Open file"` | Naslov okvirja. |
| `label` | `"~N~ame"` | Kako se imenuje vrstica za ime. |
| `history_id` | `""` | Zgodovina, v katero se zapiše polna pot; `▐↓▌` vrstice jo spusti. |
| `directory` | trenutni | Imenik, ki se prikaže najprej. |
| `wildcard` | `"*"` | Katere datoteke so prikazane. |
| `hidden` | `False` | Ali so prikazana imena, ki se začnejo s piko. |
| `ok_text` | `"O~K~"` | Napis gumba OK (*Odpri*, *Shrani*). |
| `unlisted` | `None` | Mesto, ki ga to pogovorno okno ne more prikazati (pogon drugega programa): seznama ostaneta prazna, vrstica pa se sprejme, kot je vtipkana. |

Po konstrukciji sta `directory` in `wildcard` tisto, kar je prikazano, `file_name()` pa je vrstica kot polna pot.

## Tipke

| Tipka | Kaj naredi |
|---|---|
| Enter ali dvoklik v seznamu | OK |
| Tab, Shift+Tab | Naslednji ali prejšnji kontrolnik; prazen seznam *Datoteke* se preskoči |
| Left, Right | Prejšnji ali naslednji kontrolnik, razen kadar ima tipkovnico vrstica za ime |
| Down v vrstici za ime | Spusti njeno zgodovino |
| Tipkanje v seznamu | Iskanje po njem ([FileList](file-list.md)) |
| F1, Pomoč | Ukaz `Help`, ki ga obravnava aplikacija |

## Glejte tudi

- [`FileDialog` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
