<!-- source: f2df04e013b9 -->
# FileDialog

Цео дијалог за именовање датотеке, откуцане или изабране из фасцикле у којој се налази: `TFileDialog` из DOS
Navigator-а. Састоји се од реда за име са историјом, једног [FileList](file-list.md) са фасциклама и једног са
датотекама, окна са подацима и дугмади OK, Откажи и Помоћ. Покрените га и он одговара пуном путањом или са `None`.

![Дијалог за датотеке приказује фасциклу књиге, курсор на „notes.md“](../../en/widgets/shots/file-dialog.svg)

## У означавању

`FileDialog` је и сам компонента у означавању, па је дијалог истог облика документ изведен из њега. Његова деца
задржавају своје id-ове: `target` (поље за име, [Field](field.md)), `dirs` и `files` (спискови), `info` (окно) и
`pick`, `abandon` и `helper` (дугмад).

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

## У Python-у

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

Пример прави сопствену фасциклу да би слика свуда била иста. Програм наводи праву:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` се чека (await) из задатка, никада унутар руковаоца: руковалац га покреће са `self.spawn(open_file(app))`
([Dialog](dialog.md) објашњава зашто).

Шта OK ради зависи од тога шта пише у реду за име, читано у односу на приказану фасциклу:

- џокер (`*.txt`) приказује фасциклу кроз њега, а дијалог остаје отворен;
- фасцикла се приказује, а дијалог остаје отворен;
- име у фасцикли која постоји затвара дијалог са том путањом;
- све остало се пријављује, а ред треба поново откуцати.

Списак који има тастатуру уписује своју ставку у ред за име и у окно са подацима док се курсор помера. Пуна путања
се бележи у историји `history_id`, па `▐↓▌` реда отвара раније отваране датотеке.

## Конструктор

| Кључна реч | Подразумевано | Шта је |
|---|---|---|
| `title` | `"Open file"` | Наслов оквира. |
| `label` | `"~N~ame"` | Како се зове ред за име. |
| `history_id` | `""` | Историја у коју се бележи пуна путања; `▐↓▌` реда је отвара. |
| `directory` | тренутна | Фасцикла која се прва приказује. |
| `wildcard` | `"*"` | Које се датотеке приказују. |
| `hidden` | `False` | Да ли се приказују имена која почињу тачком. |
| `ok_text` | `"O~K~"` | Натпис дугмета OK (*Отвори*, *Сачувај*). |
| `unlisted` | `None` | Место које овај дијалог не може да прикаже (уређај другог програма): спискови остају празни, а ред се прихвата онако како је откуцан. |

После конструисања, `directory` и `wildcard` су оно што се приказује, а `file_name()` је ред као пуна путања.

## Тастери

| Тастер | Шта ради |
|---|---|
| Enter или двоклик у списку | OK |
| Tab, Shift+Tab | Следећа или претходна контрола; празан списак *Датотеке* се прескаче |
| Left, Right | Претходна или следећа контрола, осим док ред за име има тастатуру |
| Down у реду за име | Отвара његову историју |
| Куцање у списку | Претражује га ([FileList](file-list.md)) |
| F1, Помоћ | Наредба `Help`, коју обрађује апликација |

## Видети такође

- [`FileDialog` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
