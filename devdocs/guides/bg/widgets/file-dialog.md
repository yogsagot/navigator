<!-- source: f2df04e013b9 -->
# FileDialog

Цял диалогов прозорец за посочване на файл, въведен или избран от директорията, в която е: `TFileDialog` на DOS
Navigator. Това е ред за име с история, [FileList](file-list.md) с директории и още един с файлове, информационен
панел и бутони OK, Отказ и Помощ. Изпълнете го и той отговаря с пълния път или с `None`.

![Файловият диалогов прозорец, показващ директорията на книга, курсорът е върху „notes.md“](../../en/widgets/shots/file-dialog.svg)

## В маркирането

`FileDialog` сам по себе си е компонент в маркирането, така че диалогов прозорец със същата форма е документ,
наследяващ от него. Дъщерните му уиджети запазват своите id: `target` (полето за име, [Field](field.md)), `dirs` и
`files` (списъците), `info` (панелът) и `pick`, `abandon` и `helper` (бутоните).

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

## В Python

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

Примерът създава собствена директория, за да е изображението еднакво навсякъде. Програмата посочва истинска:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` се изчаква от задача, никога в обработчик: обработчикът го стартира с `self.spawn(open_file(app))`
([Dialog](dialog.md) обяснява защо).

Какво прави OK зависи от това, какво пише в реда за име, прочетено спрямо показаната директория:

- шаблон (`*.txt`) показва директорията през него и диалоговият прозорец остава отворен;
- директория се показва и диалоговият прозорец остава отворен;
- име в съществуваща директория затваря диалоговия прозорец с този път;
- всичко друго се съобщава и редът трябва да се въведе отново.

Който от двата списъка има клавиатурата, поставя своя запис в реда за име и в информационния панел, докато курсорът
се движи. Пълният път се записва в историята `history_id`, така че `▐↓▌` на реда разгъва отворените преди файлове.

## Конструктор

| Ключова дума | По подразбиране | Какво е |
|---|---|---|
| `title` | `"Open file"` | Заглавието на рамката. |
| `label` | `"~N~ame"` | Как се нарича редът за име. |
| `history_id` | `""` | Историята, в която се записва пълният път; `▐↓▌` на реда я разгъва. |
| `directory` | текущата | Директорията, показана първа. |
| `wildcard` | `"*"` | Кои файлове се показват. |
| `hidden` | `False` | Дали се показват имената, започващи с точка. |
| `ok_text` | `"O~K~"` | Надписът на бутона OK (*Отваряне*, *Запис*). |
| `unlisted` | `None` | Място, което този диалогов прозорец не може да покаже (устройство на друга програма): списъците остават празни, а редът се приема така, както е въведен. |

След конструирането `directory` и `wildcard` са това, което се показва, а `file_name()` е редът като пълен път.

## Клавиши

| Клавиш | Какво прави |
|---|---|
| Enter или двойно щракване в списък | OK |
| Tab, Shift+Tab | Следващата или предишната контрола; празният списък *Файлове* се пропуска |
| Left, Right | Предишната или следващата контрола, освен докато редът за име има клавиатурата |
| Down в реда за име | Разгъва историята му |
| Писане в списък | Търси в него ([FileList](file-list.md)) |
| F1, Помощ | Командата `Help`, която приложението да обработи |

## Вижте също

- [`FileDialog` в справочника на библиотеката](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
