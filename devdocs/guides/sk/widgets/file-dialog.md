<!-- source: f2df04e013b9 -->
# FileDialog

Celé dialógové okno na pomenovanie súboru, napísaného alebo vybraného z adresára, v ktorom je: `TFileDialog` z DOS
Navigatora. Tvorí ho riadok s názvom a históriou, [FileList](file-list.md) adresárov a druhý súborov, informačný
panel a tlačidlá OK, Zrušiť a Pomoc. Spustite ho a odpovie úplnou cestou alebo `None`.

![Dialógové okno súborov so zoznamom adresára knihy, kurzor na „notes.md“](../../en/widgets/shots/file-dialog.svg)

## V značkovaní

`FileDialog` je sám značkovací komponent, takže dialógové okno rovnakého tvaru je dokument, ktorý z neho odvodzuje.
Jeho potomkovia si ponechávajú svoje id: `target` (pole s názvom, [Field](field.md)), `dirs` a `files` (zoznamy),
`info` (panel) a `pick`, `abandon` a `helper` (tlačidlá).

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

## V Pythone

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

Príklad si vytvorí vlastný adresár, aby bol obrázok všade rovnaký. Program uvedie skutočný:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

Na `execute` sa čaká z úlohy, nikdy vo vnútri obsluhy: obsluha ho spustí pomocou `self.spawn(open_file(app))`
(prečo, vysvetľuje [Dialog](dialog.md)).

Čo spraví OK, závisí od toho, čo je v riadku s názvom, čítanom relatívne k zobrazenému adresáru:

- maska (`*.txt`) zobrazí adresár cez ňu a dialógové okno zostane otvorené;
- adresár sa zobrazí a dialógové okno zostane otvorené;
- názov v existujúcom adresári zavrie dialógové okno s touto cestou;
- čokoľvek iné sa ohlási a riadok treba napísať znova.

Ten zoznam, ktorý má klávesnicu, pri pohybe kurzora vkladá svoju položku do riadku s názvom a do informačného panela.
Úplná cesta sa zaznamená do histórie `history_id`, takže `▐↓▌` riadku rozbalí predtým otvorené súbory.

## Konštruktor

| Kľúčové slovo | Predvolená hodnota | Čo to je |
|---|---|---|
| `title` | `"Open file"` | Titulok rámčeka. |
| `label` | `"~N~ame"` | Ako sa riadok s názvom volá. |
| `history_id` | `""` | História, do ktorej sa zaznamená úplná cesta; `▐↓▌` riadku ju rozbalí. |
| `directory` | aktuálny | Adresár zobrazený ako prvý. |
| `wildcard` | `"*"` | Ktoré súbory sa zobrazia. |
| `hidden` | `False` | Či sa zobrazia názvy začínajúce bodkou. |
| `ok_text` | `"O~K~"` | Popis tlačidla OK (*Otvoriť*, *Uložiť*). |
| `unlisted` | `None` | Miesto, ktoré toto dialógové okno nevie zobraziť (jednotka iného programu): zoznamy zostanú prázdne a riadok sa prijme tak, ako je napísaný. |

Po vytvorení je `directory` a `wildcard` to, čo sa zobrazuje, a `file_name()` je riadok ako úplná cesta.

## Klávesy

| Kláves | Čo robí |
|---|---|
| Enter alebo dvojklik v zozname | OK |
| Tab, Shift+Tab | Ďalší alebo predchádzajúci ovládací prvok; prázdny zoznam *Súbory* sa preskočí |
| Left, Right | Predchádzajúci alebo ďalší ovládací prvok, okrem chvíle, keď má klávesnicu riadok s názvom |
| Down v riadku s názvom | Rozbalí jeho históriu |
| Písanie v zozname | Vyhľadávanie v ňom ([FileList](file-list.md)) |
| F1, Pomoc | Príkaz `Help`, ktorý spracuje aplikácia |

## Pozri tiež

- [`FileDialog` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
