<!-- source: f2df04e013b9 -->
# FileDialog

Kisanduku kizima cha mazungumzo cha kutaja faili, kwa kuiandika au kuichagua kutoka folda iliyomo: `TFileDialog` ya DOS Navigator. Kina mstari wa jina wenye historia, [FileList](file-list.md) moja ya folda na nyingine ya faili, kidirisha cha taarifa, na OK, Cancel na Help. Kiendeshe na kinajibu njia kamili, au `None`.

![Kisanduku cha faili kikiorodhesha folda ya kitabu, kishale kikiwa kwenye "notes.md"](../../en/widgets/shots/file-dialog.svg)

## Katika markup

`FileDialog` yenyewe ni kijenzi cha markup, kwa hiyo kisanduku cha umbo lilelile ni hati inayorithi kutoka kwake. Watoto wake huhifadhi id zao: `target` ([Field](field.md) ya jina), `dirs` na `files` (orodha), `info` (kidirisha) na `pick`, `abandon` na `helper` (vitufe).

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

## Katika Python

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

Mfano hujitengenezea folda yake ili picha iwe ileile kila mahali. Programu hutaja folda halisi:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` husubiriwa (await) kutoka kwa kazi (task), kamwe si ndani ya kishughulikiaji: kishughulikiaji huianzisha kwa `self.spawn(open_file(app))` ([Dialog](dialog.md) inaeleza kwa nini).

Kile OK hufanya hutegemea kile mstari wa jina unasema, kikisomwa kulingana na folda iliyoorodheshwa:

- kadi-pori (`*.txt`) huorodhesha folda kupitia kwake, na kisanduku hubaki wazi;
- folda huorodheshwa, na kisanduku hubaki wazi;
- jina katika folda iliyopo hufunga kisanduku kwa njia hiyo;
- kitu kingine chochote huripotiwa, na mstari unapaswa kuandikwa tena.

Orodha yoyote yenye kibodi huweka kipengee chake katika mstari wa jina na kidirisha cha taarifa kishale kinaposogea. Njia kamili hurekodiwa katika historia ya `history_id`, kwa hiyo `▐↓▌` ya mstari hukunjua faili zilizofunguliwa hapo awali.

## Kiunda (constructor)

| Neno kuu | Chaguomsingi | Ni nini |
|---|---|---|
| `title` | `"Open file"` | Kichwa cha fremu. |
| `label` | `"~N~ame"` | Jina la mstari wa jina. |
| `history_id` | `""` | Historia ambamo njia kamili hurekodiwa; `▐↓▌` ya mstari huikunjua. |
| `directory` | ya sasa | Folda inayoorodheshwa kwanza. |
| `wildcard` | `"*"` | Faili zipi zinaorodheshwa. |
| `hidden` | `False` | Ikiwa majina yanayoanza na nukta yanaorodheshwa. |
| `ok_text` | `"O~K~"` | Maelezo ya kitufe cha OK (*Fungua*, *Hifadhi*). |
| `unlisted` | `None` | Mahali ambapo kisanduku hiki hakiwezi kuorodhesha (diski ya programu nyingine): orodha hubaki tupu, na mstari hujibiwa kama ulivyoandikwa. |

Baada ya kuundwa, `directory` na `wildcard` ndizo zinazoorodheshwa na `file_name()` ni mstari kama njia kamili.

## Vitufe

| Kitufe | Hufanya nini |
|---|---|
| Enter, au kubofya mara mbili katika orodha | OK |
| Tab, Shift+Tab | Kidhibiti kifuatacho au kilichotangulia; orodha tupu ya *Faili* hurukwa |
| Left, Right | Kidhibiti kilichotangulia au kifuatacho, isipokuwa mstari wa jina ukiwa na kibodi |
| Down katika mstari wa jina | Hukunjua historia yake |
| Kuandika katika orodha | Hutafuta ndani yake ([FileList](file-list.md)) |
| F1, Help | Amri ya `Help`, ili programu iishughulikie |

## Tazama pia

- [`FileDialog` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
