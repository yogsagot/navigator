<!-- source: f2df04e013b9 -->
# FileDialog

Një kuti dialogu e plotë për emërtimin e një skedari, të shkruar ose të zgjedhur nga dosja ku ndodhet: `TFileDialog`
i DOS Navigator. Përbëhet nga një rresht emri me historik, një [FileList](file-list.md) me dosje dhe një me
skedarë, një panel informacioni, si dhe OK, Anulo dhe Ndihmë. Ekzekutojeni dhe ajo përgjigjet me shtegun e plotë, ose
me `None`.

![Kutia e dialogut të skedarëve që liston dosjen e një libri, me kursorin te «notes.md»](../../en/widgets/shots/file-dialog.svg)

## Në shënjim

`FileDialog` është vetë një komponent shënjimi, prandaj një kuti dialogu me të njëjtën formë është një dokument që
rrjedh prej tij. Fëmijët e tij i mbajnë id-të e veta: `target` (emri [Field](field.md)), `dirs` dhe `files` (listat),
`info` (paneli) dhe `pick`, `abandon` e `helper` (butonat).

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

## Në Python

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

Shembulli krijon një dosje të vetën, që figura të jetë e njëjtë kudo. Një program emërton një të vërtetë:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` pritet (await) nga një detyrë, kurrë brenda një trajtuesi: një trajtues e nis me
`self.spawn(open_file(app))` ([Dialog](dialog.md) shpjegon pse).

Çfarë bën OK varet nga ajo që thotë rreshti i emrit, i lexuar në lidhje me dosjen e listuar:

- një maskë (`*.txt`) e liston dosjen përmes tij, dhe kutia e dialogut mbetet e hapur;
- një dosje listohet, dhe kutia e dialogut mbetet e hapur;
- një emër në një dosje që ekziston e mbyll kutinë e dialogut me atë shteg;
- çdo gjë tjetër raportohet, dhe rreshti duhet shkruar përsëri.

Cilado listë që ka tastierën e vendos zërin e vet në rreshtin e emrit dhe në panelin e informacionit ndërsa lëviz
kursori. Shtegu i plotë regjistrohet në historikun `history_id`, prandaj `▐↓▌` i rreshtit hap skedarët e hapur më parë.

## Konstruktori

| Fjala kyçe | Parazgjedhja | Çfarë është |
|---|---|---|
| `title` | `"Open file"` | Titulli i kornizës. |
| `label` | `"~N~ame"` | Si quhet rreshti i emrit. |
| `history_id` | `""` | Historiku ku regjistrohet shtegu i plotë; `▐↓▌` i rreshtit e hap. |
| `directory` | ajo aktuale | Direktoria që listohet e para. |
| `wildcard` | `"*"` | Cilët skedarë listohen. |
| `hidden` | `False` | Nëse listohen emrat që fillojnë me pikë. |
| `ok_text` | `"O~K~"` | Titulli i butonit OK (*Hap*, *Ruaj*). |
| `unlisted` | `None` | Një vend që kjo kuti dialogu nuk mund ta listojë (disku i një programi tjetër): listat mbeten bosh, dhe rreshti merret ashtu siç është shkruar. |

Pas ndërtimit, `directory` dhe `wildcard` janë ato që listohen, dhe `file_name()` është rreshti si shteg i plotë.

## Tastet

| Tasti | Çfarë bën |
|---|---|
| Enter, ose një klikim i dyfishtë në një listë | OK |
| Tab, Shift+Tab | Kontrolli tjetër ose i mëparshëm; një listë *Skedarët* bosh kapërcehet |
| Left, Right | Kontrolli i mëparshëm ose tjetër, përveç kur rreshti i emrit ka tastierën |
| Down në rreshtin e emrit | Hap historikun e tij |
| Shkrimi në një listë | Kërkon në të ([FileList](file-list.md)) |
| F1, Ndihmë | Komanda `Help`, që ta trajtojë aplikacioni |

## Shihni edhe

- [`FileDialog` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
