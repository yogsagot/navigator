<!-- source: f2df04e013b9 -->
# FileDialog

Файлды атауға арналған тұтас диалог терезесі: атауы теріледі немесе файл тұрған бумадан таңдалады; бұл DOS
Navigator-дың `TFileDialog` диалогы. Ол тарихы бар атау жолынан, бумалардың бір [FileList](file-list.md) тізімінен
және файлдардың бір тізімінен, ақпарат аймағынан, сондай-ақ OK, Cancel және Help батырмаларынан тұрады. Оны іске
қосыңыз, ол толық жолды немесе `None` қайтарады.

![Кітап бумасын көрсетіп тұрған файл диалогы, меңзер "notes.md" файлында](../../en/widgets/shots/file-dialog.svg)

## Белгілеуде

`FileDialog` өзі белгілеу компоненті, сондықтан осындай пішіндегі диалог терезесі -- одан туындайтын құжат. Оның
еншілес виджеттері өз id-лерін сақтайды: `target` (атау [Field](field.md) өрісі), `dirs` және `files` (тізімдер),
`info` (аймақ), сондай-ақ `pick`, `abandon` және `helper` (батырмалар).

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

## Python-да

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

Мысал өз бумасын жасайды, сонда сурет барлық жерде бірдей болады. Бағдарлама нақты буманы атайды:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` өңдеуіштің ішінде емес, тапсырмадан күтіледі (await): өңдеуіш оны `self.spawn(open_file(app))` арқылы
бастайды (себебін [Dialog](dialog.md) түсіндіреді).

OK батырмасының не істейтіні атау жолында не жазылғанына байланысты, ол көрсетілген бумаға қатысты оқылады:

- қойылмалы таңба (`*.txt`) буманы сол арқылы көрсетеді, ал диалог терезесі ашық қалады;
- бума көрсетіледі, ал диалог терезесі ашық қалады;
- бар бумадағы атау диалог терезесін сол жолмен жабады;
- басқа кез келген нәрсе туралы хабарланады, ал жолды қайта теру керек.

Пернетақта қай тізімде болса, меңзер жылжыған сайын сол тізім өз жазбасын атау жолына және ақпарат аймағына
қояды. Толық жол `history_id` тарихына жазылады, сондықтан жолдың `▐↓▌` батырмасы бұрын ашылған файлдарды ашады.

## Конструктор

| Кілттік сөз | Әдепкі | Бұл не |
|---|---|---|
| `title` | `"Open file"` | Жақтаудың тақырыбы. |
| `label` | `"~N~ame"` | Атау жолының қалай аталатыны. |
| `history_id` | `""` | Толық жол жазылатын тарих; жолдың `▐↓▌` батырмасы оны ашады. |
| `directory` | ағымдағы бума | Алғаш көрсетілетін бума. |
| `wildcard` | `"*"` | Қандай файлдар көрсетілетіні. |
| `hidden` | `False` | Нүктеден басталатын атаулар көрсетіле ме. |
| `ok_text` | `"O~K~"` | OK батырмасының жазуы (*Ашу*, *Сақтау*). |
| `unlisted` | `None` | Бұл диалог көрсете алмайтын орын (басқа бағдарламаның дискі): тізімдер бос қалады, ал жолға терілген күйінде жауап беріледі. |

Құрылғаннан кейін көрсетілетіні -- `directory` және `wildcard`, ал `file_name()` -- толық жол ретіндегі жол.

## Пернелер

| Перне | Не істейді |
|---|---|
| Enter немесе тізімдегі қос шерту | OK |
| Tab, Shift+Tab | Келесі немесе алдыңғы басқару элементі; бос *Файлдар* тізімі өткізіп жіберіледі |
| Left, Right | Алдыңғы немесе келесі басқару элементі, атау жолында пернетақта болған кезден басқа уақытта |
| Атау жолындағы Down | Оның тарихын ашу |
| Тізімде теру | Онда іздеу ([FileList](file-list.md)) |
| F1, Help | Қолданба өңдейтін `Help` пәрмені |

## Сондай-ақ қараңыз

- [`FileDialog` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
