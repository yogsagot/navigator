<!-- source: f2df04e013b9 -->
# FileDialog

Файлды атоо үчүн толук диалог — атын терип же ал турган папкадан тандап: DOS Navigator'дун `TFileDialog`. Ал тарыхы
бар ат сабынан, папкалардын жана файлдардын эки [FileList](file-list.md) тизмесинен, маалымат панелинен жана OK,
Токтотуу, Жардам баскычтарынан турат. Аны иштетсеңиз, ал толук жолду же `None` кайтарат.

![Китептин папкасын көрсөткөн файл диалогу, курсор «notes.md» үстүндө](../../en/widgets/shots/file-dialog.svg)

## Белгилөөдө

`FileDialog` өзү белгилөө компоненти, ошондуктан ушундай формадагы диалог — андан туунду документ. Анын балдары
id'лерин сактайт: `target` (ат [Field](field.md) талаасы), `dirs` жана `files` (тизмелер), `info` (панель), ошондой
эле `pick`, `abandon` жана `helper` (баскычтар).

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

## Python'до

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

Сүрөт бардык жерде бирдей болушу үчүн мисал өз папкасын түзөт. Программа чыныгы папканы атайт:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` тапшырмадан күтүлөт, эч качан иштеткичтин ичинде эмес: иштеткич аны `self.spawn(open_file(app))` менен
баштайт (себебин [Dialog](dialog.md) түшүндүрөт).

OK эмне кылары ат сабында эмне жазылганына жараша, ал тизмеленген папкага салыштырмалуу окулат:

- алмаштыруучу белги (`*.txt`) папканы ал аркылуу тизмелейт, диалог ачык калат;
- папка тизмеленет, диалог ачык калат;
- бар папкадагы ат диалогду ошол жол менен жабат;
- калганы тууралуу кабарланат, сапты кайра териш керек.

Клавиатура кайсы тизмеде болсо, курсор жылган сайын ошол тизме өз жазуусун ат сабына жана маалымат панелине коёт.
Толук жол `history_id` тарыхына жазылат, ошондуктан саптын `▐↓▌` баскычы мурда ачылган файлдарды ачылма тизмеде
көрсөтөт.

## Конструктор

| Ачкыч сөз | Демейки | Эмне |
|---|---|---|
| `title` | `"Open file"` | Рамканын аталышы. |
| `label` | `"~N~ame"` | Ат сабы эмне деп аталат. |
| `history_id` | `""` | Толук жол жазылган тарых; саптын `▐↓▌` баскычы аны ачат. |
| `directory` | учурдагы папка | Биринчи тизмеленген папка. |
| `wildcard` | `"*"` | Кайсы файлдар тизмеленет. |
| `hidden` | `False` | Чекит менен башталган аттар тизмеленеби. |
| `ok_text` | `"O~K~"` | OK баскычынын аталышы (*Ачуу*, *Сактоо*). |
| `unlisted` | `None` | Бул диалог тизмелей албаган жер (башка программанын диски): тизмелер бош калат, сап терилгендей кабыл алынат. |

Түзүлгөндөн кийин `directory` жана `wildcard` — тизмеленип жаткан нерсе, `file_name()` — сап, толук жол катары.

## Баскычтар

| Баскыч | Эмне кылат |
|---|---|
| Enter, же тизмеде кош чыкылдатуу | OK |
| Tab, Shift+Tab | Кийинки же мурунку башкаруу элементи; бош *Файлдар* тизмеси өткөрүлүп жиберилет |
| Left, Right | Мурунку же кийинки башкаруу элементи, клавиатура ат сабында турган учурдан башка |
| Ат сабында Down | Анын тарыхын ачуу |
| Тизмеде терүү | Анда издөө ([FileList](file-list.md)) |
| F1, Жардам | `Help` буйругу, аны тиркеме иштетет |

## Ошондой эле караңыз

- [`FileDialog` китепкананын маалымдамасында](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Диалогдор жана башкаруу элементтери](../09-dialogs-and-controls.md)
