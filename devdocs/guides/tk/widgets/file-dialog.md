<!-- source: f2df04e013b9 -->
# FileDialog

Faýla at bermek üçin tutuş dialog penjiresi, at ýazylýar ýa-da faýlyň bolan bukjasyndan saýlanýar: DOS Navigator-yň
`TFileDialog`-y. Ol taryhly at setirinden, bukjalaryň we faýllaryň her biri üçin bir [FileList](file-list.md)-den,
maglumat meýdançasyndan hem-de OK, *Bes et* we *Kömek* düwmelerinden ybarat. Ony işlediň, ol doly ýoly ýa-da `None`
jogap berýär.

![Kitabyň bukjasyny sanawlaýan faýl dialog penjiresi, kursor "notes.md"-de](../../en/widgets/shots/file-dialog.svg)

## Belgilemede

`FileDialog`-yň özi belgileme komponentidir, şonuň üçin şol görnüşdäki dialog penjiresi ondan önýän resminamadyr.
Onuň çagalary öz id-lerini saklaýar: `target` (at [Field](field.md)-i), `dirs` we `files` (sanawlar), `info`
(meýdança) hem-de `pick`, `abandon` we `helper` (düwmeler).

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

## Python-da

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

Suratyň hemme ýerde birmeňzeş bolmagy üçin mysal özüne bukja döredýär. Programma hakyky bukjany görkezýär:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` işleýjiniň içinde däl-de, hemişe ýumuşdan (task) garaşylýar: işleýji ony `self.spawn(open_file(app))` bilen
başladýar (munuň sebäbini [Dialog](dialog.md) düşündirýär).

OK-yň näme edýändigi at setiriniň näme diýýändigine bagly, ol sanawlanan bukja görä okalýar:

- nyşan şablony (wildcard, `*.txt`) bukjany şonuň üsti bilen sanawlaýar we dialog penjiresi açyk galýar;
- bukja sanawlanýar we dialog penjiresi açyk galýar;
- bar bolan bukjadaky at dialog penjiresini şol ýol bilen ýapýar;
- başga islendik zat habar berilýär we setiri täzeden ýazmaly bolýar.

Klawiaturasy bolan haýsy sanaw bolsa-da, kursor hereket edende öz elementini at setirine we maglumat meýdançasyna
goýýar. Doly ýol `history_id` taryhyna ýazylýar, şonuň üçin setiriň `▐↓▌`-i öň açylan faýllary açyp görkezýär.

## Konstruktor

| Açar söz | Adaty baha | Näme |
|---|---|---|
| `title` | `"Open file"` | Çarçuwanyň sözbaşysy. |
| `label` | `"~N~ame"` | At setiriniň ady. |
| `history_id` | `""` | Doly ýoluň ýazylýan taryhy; setiriň `▐↓▌`-i ony açyp görkezýär. |
| `directory` | häzirkisi | Ilki sanawlanýan bukja. |
| `wildcard` | `"*"` | Haýsy faýllaryň sanawlanýandygy. |
| `hidden` | `False` | Nokat bilen başlanýan atlaryň sanawlanýandygy. |
| `ok_text` | `"O~K~"` | OK düwmesiniň ýazgysy (*Open*, *Save*). |
| `unlisted` | `None` | Bu dialog penjiresiniň sanawlap bilmeýän ýeri (başga programmanyň diski): sanawlar boş galýar we setir ýazylyşy ýaly jogap berilýär. |

Gurlandan soň `directory` we `wildcard` sanawlanýan zat bolýar, `file_name()` bolsa doly ýol hökmündäki setirdir.

## Düwmeler

| Düwme | Näme edýär |
|---|---|
| Enter ýa-da sanawda iki gezek basmak | OK |
| Tab, Shift+Tab | Indiki ýa-da öňki dolandyryş elementi; boş *Faýllar* sanawy geçilýär |
| Left, Right | Öňki ýa-da indiki dolandyryş elementi, klawiatura at setirinde bolan wagty däl |
| At setirinde Down | Onuň taryhyny açmak |
| Sanawda ýazmak | Onda gözlemek ([FileList](file-list.md)) |
| F1, *Kömek* | Programmanyň işlemeli `Help` buýrugy |

## Şeýle hem serediň

- [`FileDialog` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
