<!-- source: f2df04e013b9 -->
# FileDialog

Цел дијалог за именување датотека, напишана или избрана од папката во која е: `TFileDialog` на DOS Navigator. Тоа
е линија за име со историја, една [FileList](file-list.md) со папки и една со датотеки, панел со информации, и OK,
*Откажи* и *Помош*. Извршете го и тој одговара со целосната патека или со `None`.

![Дијалогот за датотеки ја листа папката на една книга, курсорот е на „notes.md“](../../en/widgets/shots/file-dialog.svg)

## Во јазикот за означување

`FileDialog` и самиот е компонента во јазикот за означување, па дијалог со истиот облик е документ што произлегува
од него. Неговите деца ги задржуваат своите идентификатори: `target` (полето [Field](field.md) за името), `dirs` и
`files` (листите), `info` (панелот) и `pick`, `abandon` и `helper` (копчињата).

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

## Во Python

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

Примерот прави сопствена папка за сликата да биде иста насекаде. Програмата именува вистинска:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` се чека од задача, никогаш внатре во ракувач: ракувачот го стартува со `self.spawn(open_file(app))`
([Dialog](dialog.md) објаснува зошто).

Што прави OK зависи од тоа што пишува во линијата за име, прочитано релативно во однос на прикажаната папка:

- маска (`*.txt`) ја листа папката низ него, и дијалогот останува;
- папка се листа, и дијалогот останува;
- име во папка што постои го затвора дијалогот со таа патека;
- сè друго се пријавува, и линијата треба да се напише повторно.

Која и да е листата што ја има тастатурата, таа го става својот запис во линијата за име и во панелот со
информации додека се движи курсорот. Целосната патека се запишува во историјата `history_id`, па `▐↓▌` на линијата
ги спушта претходно отворените датотеки.

## Конструктор

| Клучен збор | Основно | Што е |
|---|---|---|
| `title` | `"Open file"` | Насловот на рамката. |
| `label` | `"~N~ame"` | Како се вика линијата за име. |
| `history_id` | `""` | Историјата во која се запишува целосната патека; `▐↓▌` на линијата ја спушта. |
| `directory` | тековната | Папката што се листа прва. |
| `wildcard` | `"*"` | Кои датотеки се листаат. |
| `hidden` | `False` | Дали се листаат имињата што почнуваат со точка. |
| `ok_text` | `"O~K~"` | Натписот на копчето OK (*Отвори*, *Зачувај*). |
| `unlisted` | `None` | Место што овој дијалог не може да го листа (уред на друга програма): листите остануваат празни, а на линијата се одговара како што е напишана. |

По конструкцијата, `directory` и `wildcard` се она што се листа, а `file_name()` е линијата како целосна патека.

## Тастери

| Тастер | Што прави |
|---|---|
| Enter или двоен клик во листа | OK |
| Tab, Shift+Tab | Следната или претходната контрола; празната листа *Датотеки* се прескокнува |
| Left, Right | Претходната или следната контрола, освен додека линијата за име ја има тастатурата |
| Down во линијата за име | Ја спушта нејзината историја |
| Пишување во листа | Пребарување во неа ([FileList](file-list.md)) |
| F1, *Помош* | Командата `Help`, за апликацијата да ја обработи |

## Видете исто така

- [`FileDialog` во референцата за библиотеката](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
