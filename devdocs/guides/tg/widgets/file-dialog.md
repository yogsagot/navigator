<!-- source: f2df04e013b9 -->
# FileDialog

Равзанаи гуфтугӯи пурра барои ном додани файл, ки чоп карда мешавад ё аз ҷузвдоне, ки дар он аст, интихоб мешавад: `TFileDialog`-и DOS Navigator. Он сатри ном бо таърих, як [FileList](file-list.md)-и ҷузвдонҳо ва якеи файлҳо, лавҳаи маълумот ва тугмаҳои OK, Cancel ва Help дорад. Онро иҷро кунед ва он роҳи пурраро ё `None`-ро ҷавоб медиҳад.

![Равзанаи гуфтугӯи файл, ки ҷузвдони китобро нишон медиҳад, курсор дар "notes.md"](../../en/widgets/shots/file-dialog.svg)

## Дар нишонагузорӣ

`FileDialog` худ компоненти нишонагузорӣ аст, бинобар ин равзанаи гуфтугӯи ҳамин шакл ҳуҷҷатест, ки аз он мерос мегирад. Фарзандонаш id-ҳои худро нигоҳ медоранд: `target` ([Field](field.md)-и ном), `dirs` ва `files` (рӯйхатҳо), `info` (лавҳа) ва `pick`, `abandon` ва `helper` (тугмаҳо).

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

## Дар Python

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

Мисол ҷузвдони худро месозад, то акс дар ҳама ҷо якхела бошад. Барнома ҷузвдони воқеиро ном мебарад:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` аз вазифа интизор карда мешавад (await), ҳеҷ гоҳ дар дохили коркардкунанда: коркардкунанда онро бо `self.spawn(open_file(app))` оғоз мекунад ([Dialog](dialog.md) сабабашро мефаҳмонад).

Он чи OK мекунад, аз он вобаста аст, ки сатри ном чӣ мегӯяд, нисбат ба ҷузвдони нишондодашуда хонда мешавад:

- аломати ҷойивазкунанда (`*.txt`) ҷузвдонро аз рӯи он нишон медиҳад ва равзанаи гуфтугӯ кушода мемонад;
- ҷузвдон нишон дода мешавад ва равзанаи гуфтугӯ кушода мемонад;
- ном дар ҷузвдони мавҷудбуда равзанаи гуфтугӯро бо ҳамон роҳ мепӯшад;
- ҳама чизи дигар ҳамчун хато хабар дода мешавад ва сатрро бояд аз нав чоп кард.

Ҳар рӯйхате, ки клавиатура дар он аст, ҳангоми ҳаракати курсор банди худро ба сатри ном ва лавҳаи маълумот мегузорад. Роҳи пурра дар таърихи `history_id` сабт мешавад, бинобар ин `▐↓▌`-и сатр файлҳои пештар кушодашударо мекушояд.

## Конструктор

| Калимаи калидӣ | Пешфарз | Чист |
|---|---|---|
| `title` | `"Open file"` | Унвони чаҳорчӯба. |
| `label` | `"~N~ame"` | Сатри ном чӣ ном дорад. |
| `history_id` | `""` | Таърихе, ки роҳи пурра дар он сабт мешавад; `▐↓▌`-и сатр онро мекушояд. |
| `directory` | ҷузвдони ҷорӣ | Ҷузвдоне, ки аввал нишон дода мешавад. |
| `wildcard` | `"*"` | Кадом файлҳо нишон дода мешаванд. |
| `hidden` | `False` | Оё номҳое, ки бо нуқта сар мешаванд, нишон дода мешаванд. |
| `ok_text` | `"O~K~"` | Навиштаҷоти тугмаи OK (*Кушодан*, *Захира*). |
| `unlisted` | `None` | Ҷое, ки ин равзанаи гуфтугӯ наметавонад нишон диҳад (диски барномаи дигар): рӯйхатҳо холӣ мемонанд ва сатр ҳамон тавре, ки чоп шудааст, ҷавоб дода мешавад. |

Пас аз сохтан `directory` ва `wildcard` он чизест, ки нишон дода мешавад ва `file_name()` сатр ҳамчун роҳи пурра аст.

## Тугмаҳо

| Тугма | Чӣ мекунад |
|---|---|
| Enter ё ду бор зер кардан дар рӯйхат | OK |
| Tab, Shift+Tab | Унсури идоракунии навбатӣ ё қаблӣ; рӯйхати холии *Файлҳо* гузаронида мешавад |
| Left, Right | Унсури идоракунии қаблӣ ё навбатӣ, ба истиснои вақте ки клавиатура дар сатри ном аст |
| Down дар сатри ном | Таърихи онро мекушояд |
| Чоп кардан дар рӯйхат | Дар он ҷустуҷӯ мекунад ([FileList](file-list.md)) |
| F1, Help | Фармони `Help`, ки барнома бояд онро коркард кунад |

## Инчунин нигаред

- [`FileDialog` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md)
