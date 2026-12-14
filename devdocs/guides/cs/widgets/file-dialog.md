<!-- source: f2df04e013b9 -->
# FileDialog

Celé dialogové okno pro pojmenování souboru, napsaného nebo vybraného z adresáře, ve kterém je: `TFileDialog` z DOS
Navigatoru. Tvoří jej řádek s názvem a historií, [FileList](file-list.md) adresářů a druhý souborů, informační
podokno a tlačítka OK, Cancel a Help. Spusťte jej a odpoví úplnou cestou, nebo `None`.

![Dialogové okno souborů s výpisem adresáře knihy, kurzor na „notes.md“](../../en/widgets/shots/file-dialog.svg)

## Ve značkování

`FileDialog` je sám značkovací komponentou, takže dialogové okno stejného tvaru je dokument, který z něj odvozuje.
Jeho potomci si ponechávají svá id: `target` ([Field](field.md) s názvem), `dirs` a `files` (seznamy), `info`
(podokno) a `pick`, `abandon` a `helper` (tlačítka).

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

Příklad si vytváří vlastní adresář, aby byl obrázek všude stejný. Program jmenuje skutečný:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

Na `execute` se čeká z úlohy (task), nikdy uvnitř obsluhy: obsluha jej spustí pomocí `self.spawn(open_file(app))`
([Dialog](dialog.md) vysvětluje proč).

Co udělá OK, závisí na tom, co říká řádek s názvem, čteno relativně k vypsanému adresáři:

- zástupný znak (`*.txt`) vypíše adresář přes tento filtr a dialogové okno zůstane otevřené;
- adresář se vypíše a dialogové okno zůstane otevřené;
- název v existujícím adresáři zavře dialogové okno s touto cestou;
- cokoli jiného se ohlásí a řádek je třeba napsat znovu.

Ten seznam, který má klávesnici, vkládá svou položku do řádku s názvem a do informačního podokna, jak se kurzor
pohybuje. Úplná cesta se zaznamená do historie `history_id`, takže `▐↓▌` řádku rozbalí dříve otevřené soubory.

## Konstruktor

| Klíčové slovo | Výchozí | Co to je |
|---|---|---|
| `title` | `"Open file"` | Titulek rámečku. |
| `label` | `"~N~ame"` | Jak se řádek s názvem jmenuje. |
| `history_id` | `""` | Historie, do které se zaznamená úplná cesta; `▐↓▌` řádku ji rozbalí. |
| `directory` | aktuální adresář | Adresář vypsaný jako první. |
| `wildcard` | `"*"` | Které soubory se vypisují. |
| `hidden` | `False` | Zda se vypisují názvy začínající tečkou. |
| `ok_text` | `"O~K~"` | Popisek tlačítka OK (*Otevřít*, *Uložit*). |
| `unlisted` | `None` | Místo, které toto dialogové okno nedokáže vypsat (jednotka jiného programu): seznamy zůstanou prázdné a řádek se zodpoví tak, jak byl napsán. |

Po konstrukci je `directory` a `wildcard` tím, co je vypsáno, a `file_name()` je řádek jako úplná cesta.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| Enter nebo dvojklik v seznamu | OK |
| Tab, Shift+Tab | Další nebo předchozí ovládací prvek; prázdný seznam *Soubory* se přeskočí |
| Left, Right | Předchozí nebo další ovládací prvek, kromě doby, kdy má klávesnici řádek s názvem |
| Down v řádku s názvem | Rozbalí jeho historii |
| Psaní v seznamu | Vyhledává v něm ([FileList](file-list.md)) |
| F1, Help | Příkaz `Help`, který obslouží aplikace |

## Viz také

- [`FileDialog` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
