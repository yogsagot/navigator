<!-- source: f2df04e013b9 -->
# FileDialog

Цілий діалог для того, щоб назвати файл, набравши ім'я або вибравши його з каталогу, де він лежить: `TFileDialog`
DOS Navigator. Це рядок імені з історією, [FileList](file-list.md) каталогів і ще один -- файлів, інформаційна
панель, а також кнопки OK, *Скасувати* і *Довідка*. Запустіть його, і він поверне повний шлях або `None`.

![Діалог файлів зі вмістом каталогу книги, курсор на «notes.md»](../../en/widgets/shots/file-dialog.svg)

## У розмітці

`FileDialog` сам є компонентом розмітки, тож діалог такої самої форми -- це документ, похідний від нього. Його
дочірні віджети зберігають свої id: `target` (рядок імені, [Field](field.md)), `dirs` і `files` (списки), `info`
(панель) та `pick`, `abandon` і `helper` (кнопки).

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

Приклад створює власний каталог, щоб малюнок усюди був однаковий. Програма називає справжній:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` очікують (await) із завдання, ніколи всередині обробника: обробник запускає його через
`self.spawn(open_file(app))` ([Dialog](dialog.md) пояснює чому).

Що робить OK, залежить від того, що написано в рядку імені, прочитаному відносно показаного каталогу:

- шаблон (`*.txt`) показує каталог крізь нього, і діалог лишається відкритим;
- каталог показується, і діалог лишається відкритим;
- ім'я в каталозі, що існує, закриває діалог із цим шляхом;
- про все інше повідомляється, і рядок треба набрати знову.

Той список, у якому клавіатура, під час руху курсора ставить свій пункт у рядок імені та в інформаційну панель.
Повний шлях записується в історію `history_id`, тож `▐↓▌` рядка розгортає раніше відкриті файли.

## Конструктор

| Ключове слово | Типово | Що це |
|---|---|---|
| `title` | `"Open file"` | Заголовок рамки. |
| `label` | `"~N~ame"` | Як називається рядок імені. |
| `history_id` | `""` | Історія, у яку записується повний шлях; `▐↓▌` рядка розгортає її. |
| `directory` | поточний | Каталог, показаний першим. |
| `wildcard` | `"*"` | Які файли показуються. |
| `hidden` | `False` | Чи показуються імена, що починаються з крапки. |
| `ok_text` | `"O~K~"` | Надпис кнопки OK (*Відкрити*, *Зберегти*). |
| `unlisted` | `None` | Місце, вміст якого цей діалог показати не може (диск іншої програми): списки лишаються порожніми, а рядок приймається таким, як його набрано. |

Після створення `directory` і `wildcard` -- це те, що показується, а `file_name()` -- рядок як повний шлях.

## Клавіші

| Клавіша | Що робить |
|---|---|
| Enter або подвійне клацання в списку | OK |
| Tab, Shift+Tab | Наступний чи попередній елемент керування; порожній список *Файли* пропускається |
| Left, Right | Попередній чи наступний елемент керування, крім часу, коли клавіатура в рядку імені |
| Down у рядку імені | Розгорнути його історію |
| Набір у списку | Пошук у ньому ([FileList](file-list.md)) |
| F1, *Довідка* | Команда `Help`, яку обробляє застосунок |

## Див. також

- [`FileDialog` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
