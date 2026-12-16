<!-- source: f2df04e013b9 -->
# FileDialog

Heill svargluggi til að nefna skrá, slegna inn eða valda úr möppunni sem hún er í: `TFileDialog` DOS Navigator. Hann
er nafnalína með ferli, einn [FileList](file-list.md) fyrir möppur og annar fyrir skrár, upplýsingasvæði og hnapparnir
*Í lagi*, *Hætta við* og *Hjálp*. Keyrðu hann og hann svarar með allri slóðinni, eða `None`.

![Skráasvarglugginn sýnir möppu bókar, bendillinn á „notes.md“](../../en/widgets/shots/file-dialog.svg)

## Í ívafi

`FileDialog` er sjálfur ívafsíhlutur, svo svargluggi af sömu lögun er skjal sem leiðir af honum. Börn hans halda
auðkennum sínum: `target` (nafna-[Field](field.md)), `dirs` og `files` (listarnir), `info` (svæðið), og `pick`,
`abandon` og `helper` (hnapparnir).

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

## Í Python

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

Dæmið býr til sína eigin möppu svo að myndin sé alls staðar eins. Forrit nefnir raunverulega möppu:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

Beðið er eftir `execute` úr verki, aldrei inni í meðhöndlara: meðhöndlari ræsir það með `self.spawn(open_file(app))`
([Dialog](dialog.md) útskýrir hvers vegna).

Hvað *Í lagi* gerir fer eftir því hvað nafnalínan segir, lesið miðað við möppuna sem er sýnd:

- algildistákn (`*.txt`) sýnir möppuna í gegnum það, og svarglugginn helst uppi;
- mappa er sýnd, og svarglugginn helst uppi;
- nafn í möppu sem er til lokar svarglugganum með þeirri slóð;
- allt annað er tilkynnt, og slá þarf línuna inn aftur.

Sá listi sem hefur lyklaborðið setur færslu sína í nafnalínuna og upplýsingasvæðið um leið og bendillinn færist. Öll
slóðin er skráð í ferilinn `history_id`, svo `▐↓▌` línunnar fellir niður skrárnar sem áður voru opnaðar.

## Smiður

| Lykilorðsrök | Sjálfgefið | Hvað þau eru |
|---|---|---|
| `title` | `"Open file"` | Titill rammans. |
| `label` | `"~N~ame"` | Hvað nafnalínan heitir. |
| `history_id` | `""` | Ferillinn sem öll slóðin er skráð í; `▐↓▌` línunnar fellir hann niður. |
| `directory` | núverandi mappa | Mappan sem er sýnd fyrst. |
| `wildcard` | `"*"` | Hvaða skrár eru sýndar. |
| `hidden` | `False` | Hvort nöfn sem byrja á punkti eru sýnd. |
| `ok_text` | `"O~K~"` | Yfirskrift hnappsins *Í lagi* (*Opna*, *Vista*). |
| `unlisted` | `None` | Staður sem þessi svargluggi getur ekki sýnt (drif annars forrits): listarnir haldast tómir og línunni er svarað eins og hún var slegin inn. |

Eftir smíðina eru `directory` og `wildcard` það sem er sýnt og `file_name()` er línan sem öll slóð.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Enter, eða tvísmellur í lista | *Í lagi* |
| Tab, Shift+Tab | Næsta eða fyrri stýring; tómum lista *Skrár* er sleppt |
| Left, Right | Fyrri eða næsta stýring, nema meðan nafnalínan hefur lyklaborðið |
| Down í nafnalínunni | Fellir niður feril hennar |
| Innsláttur í lista | Leitar í honum ([FileList](file-list.md)) |
| F1, Help | Skipunin `Help`, sem forritið meðhöndlar |

## Sjá einnig

- [`FileDialog` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
