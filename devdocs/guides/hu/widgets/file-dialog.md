<!-- source: f2df04e013b9 -->
# FileDialog

Egy teljes párbeszédablak egy fájl megnevezésére, begépelve vagy kiválasztva abból a könyvtárból, amelyben van: a
DOS Navigator `TFileDialog`-ja. Egy előzményekkel rendelkező névsorból, egy könyvtárakat és egy fájlokat mutató
[FileList](file-list.md)-ből, egy információs panelből, valamint OK, Mégse és Súgó gombokból áll. Futtassa, és a
teljes elérési utat adja vissza, vagy `None`-t.

![A fájlpárbeszédablak egy könyv könyvtárát listázza, a kurzor a „notes.md” fájlon](../../en/widgets/shots/file-dialog.svg)

## A jelölőnyelvben

A `FileDialog` maga is jelölésben írt komponens, így egy ugyanilyen alakú párbeszédablak egy belőle származó
dokumentum. A gyermekei megtartják az azonosítójukat: `target` (a név [Field](field.md)-je), `dirs` és `files` (a
listák), `info` (a panel), valamint `pick`, `abandon` és `helper` (a gombok).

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

## Pythonban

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

A példa saját könyvtárat készít, hogy a kép mindenhol ugyanaz legyen. Egy program valódi könyvtárat nevez meg:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

Az `execute`-ot egy feladatból várja be (await), sosem egy kezelőn belül: a kezelő a
`self.spawn(open_file(app))` hívással indítja el (a [Dialog](dialog.md) elmagyarázza, miért).

Hogy az OK mit tesz, az attól függ, mi áll a névsorban, a listázott könyvtárhoz képest értelmezve:

- egy helyettesítő karakteres minta (`*.txt`) ezen keresztül listázza a könyvtárat, és a párbeszédablak nyitva
  marad;
- egy könyvtárat kilistáz, és a párbeszédablak nyitva marad;
- egy létező könyvtárban lévő név ezzel az elérési úttal zárja be a párbeszédablakot;
- minden mást jelez, és a sort újra kell gépelni.

Amelyik lista a billentyűzetet birtokolja, az a kurzor mozgásával a saját elemét a névsorba és az információs
panelbe teszi. A teljes elérési út a `history_id` előzményeibe kerül, így a sor `▐↓▌` gombja a korábban megnyitott
fájlokat gördíti le.

## Konstruktor

| Kulcsszó | Alapérték | Mi ez |
|---|---|---|
| `title` | `"Open file"` | A keret címe. |
| `label` | `"~N~ame"` | A névsor felirata. |
| `history_id` | `""` | Az előzmények, amelyekbe a teljes elérési út kerül; a sor `▐↓▌` gombja ezt gördíti le. |
| `directory` | az aktuális | Az elsőként listázott könyvtár. |
| `wildcard` | `"*"` | Mely fájlok kerülnek a listába. |
| `hidden` | `False` | Listázza-e a ponttal kezdődő neveket. |
| `ok_text` | `"O~K~"` | Az OK gomb felirata (*Nyit*, *Mentés*). |
| `unlisted` | `None` | Egy hely, amelyet ez a párbeszédablak nem tud listázni (egy másik program meghajtója): a listák üresek maradnak, és a sor úgy érvényes, ahogyan begépelték. |

Létrehozás után a `directory` és a `wildcard` az, ami listázva van, a `file_name()` pedig a sor teljes elérési
útként.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Enter, vagy dupla kattintás egy listában | OK |
| Tab, Shift+Tab | A következő vagy az előző vezérlőelem; egy üres *Fájlok* lista kimarad |
| Left, Right | Az előző vagy a következő vezérlőelem, kivéve amíg a névsor birtokolja a billentyűzetet |
| Down a névsorban | Legördíti az előzményeit |
| Gépelés egy listában | Keresés benne ([FileList](file-list.md)) |
| F1, Súgó | A `Help` parancs, amelyet az alkalmazás kezel |

## Lásd még

- [`FileDialog` a könyvtári referenciában](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
