<!-- source: f2df04e013b9 -->
# FileDialog

Ամբողջական երկխոսության պատուհան ֆայլ անվանելու համար՝ մուտքագրված կամ ընտրված այն թղթապանակից, որում այն գտնվում է. DOS Navigator-ի `TFileDialog`-ը։ Այն կազմված է պատմությամբ անվան տողից, թղթապանակների մեկ [FileList](file-list.md)-ից և ֆայլերի մեկից, տեղեկատվական վահանակից և *OK*, *Չեղարկել* և *Ուղեցույց* կոճակներից։ Գործարկեք այն, և այն կպատասխանի ամբողջական ուղով կամ `None`-ով։

![Ֆայլի երկխոսության պատուհանը՝ գրքի թղթապանակի ցուցակով, կուրսորը «notes.md»-ի վրա](../../en/widgets/shots/file-dialog.svg)

## Նշագրման մեջ

`FileDialog`-ն ինքնին նշագրման բաղադրիչ է, ուստի նույն ձևի երկխոսության պատուհանը դրանից ժառանգող փաստաթուղթ է։ Նրա զավակները պահում են իրենց id-ները. `target` (անվան [Field](field.md)-ը), `dirs` և `files` (ցուցակները), `info` (վահանակը), և `pick`, `abandon` և `helper` (կոճակները)։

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

## Python-ում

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

Օրինակը ստեղծում է իր սեփական թղթապանակը, որպեսզի նկարը ամենուր նույնը լինի։ Ծրագիրը նշում է իրականը.

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute`-ը սպասվում է (await) առաջադրանքից, երբեք մշակիչի ներսում. մշակիչը այն սկսում է `self.spawn(open_file(app))`-ով ([Dialog](dialog.md)-ը բացատրում է, թե ինչու)։

Թե ինչ է անում OK-ը, կախված է նրանից, թե ինչ է գրված անվան տողում՝ կարդացված ցուցակված թղթապանակի նկատմամբ.

- դիմակը (`*.txt`) ցուցակում է թղթապանակը դրանով, և երկխոսության պատուհանը մնում է բաց.
- թղթապանակը ցուցակվում է, և երկխոսության պատուհանը մնում է բաց.
- գոյություն ունեցող թղթապանակում գտնվող անունը փակում է երկխոսության պատուհանը այդ ուղով.
- մնացած ամեն ինչի մասին հաղորդվում է, և տողը պետք է նորից մուտքագրել։

Որ ցուցակն էլ որ ստեղնաշարն ունենա, կուրսորի շարժվելիս իր տարրը դնում է անվան տողում և տեղեկատվական վահանակում։ Ամբողջական ուղին գրանցվում է `history_id` պատմության մեջ, ուստի տողի `▐↓▌`-ը բացում է նախկինում բացված ֆայլերը։

## Կոնստրուկտոր

| Անվանված արգումենտ | Լռելյայն | Ինչ է այն |
|---|---|---|
| `title` | `"Open file"` | Շրջանակի վերնագիրը։ |
| `label` | `"~N~ame"` | Ինչպես է կոչվում անվան տողը։ |
| `history_id` | `""` | Պատմությունը, որում գրանցվում է ամբողջական ուղին. տողի `▐↓▌`-ը բացում է այն։ |
| `directory` | ընթացիկը | Առաջինը ցուցակվող թղթապանակը։ |
| `wildcard` | `"*"` | Որ ֆայլերն են ցուցակվում։ |
| `hidden` | `False` | Արդյոք կետով սկսվող անունները ցուցակվում են։ |
| `ok_text` | `"O~K~"` | OK կոճակի մակագրությունը (*Բացել*, *Պահել*)։ |
| `unlisted` | `None` | Տեղ, որը այս երկխոսության պատուհանը չի կարող ցուցակել (այլ ծրագրի սկավառակ). ցուցակները մնում են դատարկ, և տողին պատասխանվում է այնպես, ինչպես մուտքագրված է։ |

Կառուցելուց հետո `directory`-ն և `wildcard`-ը այն են, ինչ ցուցակված է, իսկ `file_name()`-ը տողն է՝ որպես ամբողջական ուղի։

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Enter, կամ կրկնակի սեղմում ցուցակում | OK |
| Tab, Shift+Tab | Հաջորդ կամ նախորդ կառավարման տարրը. դատարկ *Ֆայլեր* ցուցակը բաց է թողնվում |
| Left, Right | Նախորդ կամ հաջորդ կառավարման տարրը, բացի այն դեպքից, երբ ստեղնաշարն անվան տողում է |
| Down անվան տողում | Բացել դրա պատմությունը |
| Մուտքագրում ցուցակում | Որոնում է դրանում ([FileList](file-list.md)) |
| F1, *Ուղեցույց* | `Help` հրամանը, որը մշակում է հավելվածը |

## Տե՛ս նաև

- [`FileDialog` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
