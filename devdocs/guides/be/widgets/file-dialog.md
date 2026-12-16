<!-- source: f2df04e013b9 -->
# FileDialog

Цэлы дыялог, каб назваць файл — увёўшы імя або выбраўшы яго з тэчкі, у якой ён ляжыць: `TFileDialog` з DOS Navigator. Гэта радок імені з гісторыяй, [FileList](file-list.md) тэчак і такі ж спіс файлаў, панэль звестак і кнопкі OK, *Скасаваць* і *Дапамога*. Запусціце яго, і ён адкажа поўным шляхам або `None`.

![Дыялог файла са спісам тэчкі кнігі, курсор на «notes.md»](../../en/widgets/shots/file-dialog.svg)

## У разметцы

`FileDialog` сам з'яўляецца кампанентам разметкі, таму дыялог такой жа формы — гэта дакумент, вытворны ад яго. Яго даччыныя віджэты захоўваюць свае id: `target` (поле імені, [Field](field.md)), `dirs` і `files` (спісы), `info` (панэль звестак) і `pick`, `abandon` і `helper` (кнопкі).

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

## У Python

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

Прыклад стварае ўласную тэчку, каб малюнак быў аднолькавы ўсюды. Праграма называе сапраўдную:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` чакаецца (await) з задачы, ніколі ўнутры апрацоўшчыка: апрацоўшчык запускае яго праз `self.spawn(open_file(app))` ([Dialog](dialog.md) тлумачыць, чаму).

Што робіць OK, залежыць ад таго, што напісана ў радку імені, прачытанага адносна паказанай тэчкі:

- шаблон (`*.txt`) паказвае тэчку праз яго, і дыялог застаецца адкрытым;
- тэчка паказваецца, і дыялог застаецца адкрытым;
- імя ў тэчцы, якая існуе, закрывае дыялог з гэтым шляхам;
- пра ўсё астатняе паведамляецца, і радок трэба ўвесці зноў.

Той спіс, у якога клавіятура, пры руху курсора ставіць свой элемент у радок імені і ў панэль звестак. Поўны шлях запісваецца ў гісторыю `history_id`, таму `▐↓▌` радка разгортвае файлы, адкрытыя раней.

## Канструктар

| Ключавое слова | Па змаўчанні | Што гэта |
|---|---|---|
| `title` | `"Open file"` | Загаловак рамкі. |
| `label` | `"~N~ame"` | Як называецца радок імені. |
| `history_id` | `""` | Гісторыя, у якую запісваецца поўны шлях; `▐↓▌` радка яе разгортвае. |
| `directory` | бягучая | Тэчка, якая паказваецца першай. |
| `wildcard` | `"*"` | Якія файлы паказваюцца. |
| `hidden` | `False` | Ці паказваюцца імёны, што пачынаюцца з кропкі. |
| `ok_text` | `"O~K~"` | Подпіс кнопкі OK (*Адкрыць*, *Захаваць*). |
| `unlisted` | `None` | Месца, якое гэты дыялог не можа паказаць (дыск іншай праграмы): спісы застаюцца пустымі, а радок прымаецца так, як уведзены. |

Пасля стварэння `directory` і `wildcard` — гэта тое, што паказваецца, а `file_name()` — радок як поўны шлях.

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Enter або падвойная пстрычка ў спісе | OK |
| Tab, Shift+Tab | Наступны або папярэдні элемент кіравання; пусты спіс *Файлы* прапускаецца |
| Left, Right | Папярэдні або наступны элемент кіравання, акрамя часу, калі клавіятура ў радка імені |
| Down у радку імені | Разгарнуць яго гісторыю |
| Набор тэксту ў спісе | Пошук у ім ([FileList](file-list.md)) |
| F1, *Дапамога* | Каманда `Help`, якую апрацоўвае праграма |

## Глядзіце таксама

- [`FileDialog` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
