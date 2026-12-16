<!-- source: f2df04e013b9 -->
# FileDialog

Diyalogeke tevahî ji bo navdana pelekê, bi nivîsandinê an bi hilbijartinê ji peldanka ku tê de ye: `TFileDialog`-a
DOS Navigator-ê. Ew rêzeke navê bi dîrokê ye, [FileList](file-list.md)-ek ji peldankan û yek ji pelan, paneyeke
agahiyan, û OK, Betal û Alîkarî. Wê bixebitîne û ew bi rêya tevahî bersiv dide, an bi `None`.

![Diyaloga pelan ku peldanka pirtûkekê lîste dike, nîşanker li ser "notes.md"](../../en/widgets/shots/file-dialog.svg)

## Di nîşankirinê de

`FileDialog` bi xwe pêkhateyeke nîşankirinê ye, ji ber vê yekê diyalogeke bi heman şiklî belgeyek e ku jê tê derxistin.
Zarokên wê id-yên xwe diparêzin: `target` ([Field](field.md)-a navê), `dirs` û `files` (lîste), `info` (pane), û
`pick`, `abandon` û `helper` (bişkojk).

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

## Di Python-ê de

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

Mînak peldankeke xwe çêdike da ku wêne li her derê heman be. Bernameyek yeke rastîn bi nav dike:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` ji erkekê (task) tê await kirin, qet di hundirê handler-ekê de nayê: handler wê bi
`self.spawn(open_file(app))` dide destpêkirin ([Dialog](dialog.md) sedemê rave dike).

OK çi dike bi ya ku rêza navê dibêje ve girêdayî ye, li gorî peldanka lîstekirî tê xwendin:

- maskeyek (`*.txt`) peldankê bi wê lîste dike, û diyalog vekirî dimîne;
- peldankek tê lîstekirin, û diyalog vekirî dimîne;
- navek di peldankeke heyî de diyalogê bi wê rêyê digire;
- her tiştê din tê ragihandin, û divê rêz dîsa were nivîsandin.

Kîjan lîste klavyeyê bigire, dema nîşanker diçe, tomara xwe dixe rêza navê û paneya agahiyan. Rêya tevahî di dîroka
`history_id` de tê tomarkirin, ji ber vê yekê `▐↓▌`-a rêzê pelên berê vekirî dadixe.

## Constructor (avaker)

| Keyword (peyva sereke) | Pêşdanasîn | Çi ye |
|---|---|---|
| `title` | `"Open file"` | Sernavê çarçoveyê. |
| `label` | `"~N~ame"` | Navê rêza navê. |
| `history_id` | `""` | Dîroka ku rêya tevahî tê de tê tomarkirin; `▐↓▌`-a rêzê wê dadixe. |
| `directory` | ya niha | Peldanka ku pêşî tê lîstekirin. |
| `wildcard` | `"*"` | Kîjan pel tên lîstekirin. |
| `hidden` | `False` | Gelo navên ku bi xalekê dest pê dikin tên lîstekirin. |
| `ok_text` | `"O~K~"` | Sernavê bişkojka OK (*Veke*, *Tomar*). |
| `unlisted` | `None` | Cihekî ku ev diyalog nikare lîste bike (dîska bernameyeke din): lîste vala dimînin, û rêz wekî hatiye nivîsandin tê bersivandin. |

Piştî avakirinê, `directory` û `wildcard` ew in ku tê lîstekirin û `file_name()` rêz e wekî rêyeke tevahî.

## Bişkojk

| Bişkojk | Çi dike |
|---|---|
| Enter, an du tikandin di lîsteyekê de | OK |
| Tab, Shift+Tab | Kontrola din an ya berê; lîsteya *Pel* a vala tê derbaskirin |
| Left, Right | Kontrola berê an ya din, ji bilî dema rêza navê klavyeyê digire |
| Down di rêza navê de | Dîroka wê dadixe |
| Nivîsandin di lîsteyekê de | Lê digere ([FileList](file-list.md)) |
| F1, Alîkarî | Fermana `Help`, ji bo ku sepan bi rê ve bibe |

## Binêre jî

- [`FileDialog` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
