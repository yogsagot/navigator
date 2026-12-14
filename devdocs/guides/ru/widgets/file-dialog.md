<!-- source: f2df04e013b9 -->
# FileDialog

Целый диалог для указания файла, набранного или выбранного из каталога, где он лежит: `TFileDialog` DOS Navigator.
Это строка имени с историей, [FileList](file-list.md) каталогов и ещё один -- файлов, информационная панель и кнопки
OK, Cancel и Help. Запустите его, и он ответит полным путём или `None`.

![Диалог файла со списком каталога книги, курсор на "notes.md"](../../en/widgets/shots/file-dialog.svg)

## В разметке

`FileDialog` сам является компонентом разметки, поэтому диалог той же формы -- это документ, производный от него. Его
потомки сохраняют свои id: `target` ([Field](field.md) имени), `dirs` и `files` (списки), `info` (панель) и `pick`,
`abandon` и `helper` (кнопки).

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

## На Python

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

Пример создаёт собственный каталог, чтобы картинка везде была одинаковой. Программа указывает настоящий:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` ожидается из задачи, а не внутри обработчика: обработчик запускает его через `self.spawn(open_file(app))`
([Dialog](dialog.md) объясняет почему).

Что делает OK, зависит от того, что написано в строке имени, прочитанного относительно показанного каталога:

- шаблон (`*.txt`) показывает каталог через него, и диалог остаётся открытым;
- каталог показывается, и диалог остаётся открытым;
- имя в существующем каталоге закрывает диалог с этим путём;
- обо всём остальном сообщается, и строку нужно набрать снова.

Тот список, у которого клавиатура, при движении курсора помещает свой элемент в строку имени и в информационную
панель. Полный путь записывается в историю `history_id`, поэтому `▐↓▌` строки выбрасывает открытые раньше файлы.

## Конструктор

| Ключевой аргумент | По умолчанию | Что это |
|---|---|---|
| `title` | `"Open file"` | Заголовок рамки. |
| `label` | `"~N~ame"` | Как называется строка имени. |
| `history_id` | `""` | История, в которую записывается полный путь; её выбрасывает `▐↓▌` строки. |
| `directory` | текущий | Каталог, показываемый первым. |
| `wildcard` | `"*"` | Какие файлы показываются. |
| `hidden` | `False` | Показываются ли имена, начинающиеся с точки. |
| `ok_text` | `"O~K~"` | Надпись кнопки OK (*Открыть*, *Сохранить*). |
| `unlisted` | `None` | Место, которое этот диалог не может показать (диск другой программы): списки остаются пустыми, а строка принимается как набрана. |

После создания `directory` и `wildcard` -- то, что показывается, а `file_name()` -- строка в виде полного пути.

## Клавиши

| Клавиша | Что делает |
|---|---|
| Enter или двойной щелчок в списке | OK |
| Tab, Shift+Tab | Следующий или предыдущий элемент управления; пустой список *Файлы* пропускается |
| Left, Right | Предыдущий или следующий элемент управления, кроме времени, когда клавиатура у строки имени |
| Down в строке имени | Выбросить её историю |
| Набор текста в списке | Поиск по нему ([FileList](file-list.md)) |
| F1, Help | Команда `Help`, которую обрабатывает приложение |

## См. также

- [`FileDialog` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
