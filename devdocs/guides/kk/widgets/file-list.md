<!-- source: cef12f25ee01 -->
# FileList

Файл диалогының тізімдерінің бірі, оның файлдары немесе бумалары: DOS Navigator-дың `TFileList` және
`TDirectoryList`. Бұл -- `FileItem` жазбаларының [ListViewer](list-viewer.md)-і, бума атауы `/` таңбасымен
аяқталады, ал теру оның ішінен іздейді. Оның жанында `FileInfoPane` тұрады: файл диалогының тізімдерінің астындағы,
олардың қайда екенін және меңзердің неде тұрғанын айтатын екі жол.

![Екі тізімдегі бумалар мен файлдар, олардың астындағы ақпарат тақтасы «notes.md» файлын сипаттайды](../../en/widgets/shots/file-list.svg)

## Белгілеуде

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileList
from navml.widgets.dialog.label import Label

#: Pick a file from one directory.
PickDialog(Dialog):
    modal_width: 50
    modal_height: 16
    title: "Pick a file"

    Label:
        x: 2
        y: 2
        width: dirs.width
        text: "~D~irectories"
        link: dirs

    FileList:
        id: dirs
        framed: False
        x: 3
        y: 3
        width: 14
        height: 6

    Label:
        x: 19
        y: 2
        width: files.width
        text: "~F~iles"
        link: files

    FileList:
        id: files
        framed: False
        x: 20
        y: 3
        height: 6
        anchors:
            right: 3

    FileInfoPane:
        id: info
        y: 9
        height: 2
        anchors:
            left: 1
            right: 1
```

Тізімдер Python-нан `show(items)` арқылы толтырылады, ол тізімді басынан көрсетеді және іздеуді жаңадан бастайды.
Enter немесе қос шерту элементпен бірге `ChosenEvent` оқиғасын жібереді (emit), ол Python жартысына
`on_files_chosen` және `on_dirs_chosen` ретінде жетеді. Тақта бағдарлама оның `item`-іне не қойса, соған ереді.
[FileDialog](file-dialog.md) -- осының бәрі өзара жалғанған түрі.

## Python-да

<!-- shot: 54x18 -->
```python
import time

from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.file_list import FileInfoPane, FileItem, FileList
from navml.widgets.dialog.label import Label

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> Dialog:
    dialog = Dialog(title="Pick a file", modal_width=50, modal_height=16)
    dirs = FileList(parent=dialog, x=3, y=3, width=14, height=6, framed=False)
    files = FileList(parent=dialog, x=20, y=3, width=27, height=6, framed=False)
    Label(parent=dialog, x=2, y=2, width=14, text="~D~irectories", link=dirs)
    Label(parent=dialog, x=19, y=2, width=27, text="~F~iles", link=files)
    info = FileInfoPane(parent=dialog, x=1, y=9, width=48, height=2)

    dirs.show([FileItem("..", True, 0, WHEN), FileItem("drafts", True, 0, WHEN), FileItem("images", True, 0, WHEN)])
    files.show([
        FileItem("chapter-1.md", False, 18_204, WHEN),
        FileItem("chapter-2.md", False, 21_977, WHEN),
        FileItem("notes.md", False, 3_412, WHEN),
        FileItem("outline.txt", False, 960, WHEN),
    ])
    files.cursor = 2
    info.path = "/home/ann/book/*"
    info.item = files.selected
    return dialog
```

Бағдарлама әдетте нақты буманы `scan(directory, wildcard, hidden)` арқылы оқиды, ол екі жартысын да қайтарады:
алмастырғыш таңбаға сәйкес келетін файлдарды атауы бойынша және `..` бірінші тұрған бумаларды. Ол дискіні күтеді,
сондықтан оны ағында оқыңыз, `FileDialog` мұны [`Background`](../../../reference/navml/background.md#background)
арқылы істейтіні сияқты:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `items` | `[]` | Тізімдегі `FileItem`-дер; оны `show()` арқылы толтырыңыз. |
| `search` | `""` | Тізімнен іздеу үшін терілген мәтін. |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md)-дікі сияқты. |

`FileItem(name, is_dir, size=0, mtime=0.0)` -- тізім ұстайтын және тақта көрсететін нәрсе.

`FileInfoPane`:

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `path` | `""` | Бірінші жол: тізілген бума мен алмастырғыш таңба. |
| `item` | `None` | Екінші жолда сипатталатын жазба: атауы, өлшемі немесе *Бума* сөзі, күні. |
| `name_width` | `12` | Атау бағанының ені: тізімдегі ең ұзын атау, кемінде он екі. |

Тақтаның күнді қалай жазатынын `FileInfoPane.stamp` анықтайды, ол секундтардың функциясы (қолданба оны класта
ауыстырмаса, `DD-MM-YY HH:MM`).

## Оқиғалар мен пернелер

| Перне | Не істейді |
|---|---|
| Теру | Терілгенмен басталатын бірінші жазбаға өтеді, әріп регистріне қарамай; ештеңе басталмайтын әріп елеусіз қалады |
| Backspace | Іздеуге терілген соңғы әріпті қайтарып алады |
| Up, Down, PgUp, PgDn, Home, End | Тізімдегідей жылжиды және іздеуді жаңадан бастайды |
| Enter, қос шерту | `ChosenEvent(item)` жібереді (`on_chosen` немесе ата-ана виджетте `on_<id>_chosen`) |

## Сондай-ақ қараңыз

- [`FileList` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
