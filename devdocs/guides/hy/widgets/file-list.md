<!-- source: cef12f25ee01 -->
# FileList

Ֆայլի երկխոսության պատուհանի ցուցակներից մեկը՝ նրա ֆայլերը կամ թղթապանակները. DOS Navigator-ի `TFileList`-ը և `TDirectoryList`-ը։ Այն `FileItem` գրառումների [ListViewer](list-viewer.md) է, թղթապանակի անունն ավարտվում է `/`-ով, և մուտքագրումը որոնում է դրանում։ Նրա կողքին դրվում է `FileInfoPane`-ը՝ ֆայլի երկխոսության պատուհանի ցուցակների տակ գտնվող երկու տողը, որոնք ասում են, թե որտեղ են դրանք և ինչի վրա է կուրսորը։

![Թղթապանակներ և ֆայլեր երկու ցուցակում, դրանց տակ՝ տեղեկատվական վահանակը, որը նկարագրում է «notes.md»-ը](../../en/widgets/shots/file-list.svg)

## Նշագրման մեջ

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

Ցուցակները լրացվում են Python-ից `show(items)`-ով, որը ցուցակում է վերևից և որոնումը սկսում նորից։ Enter-ը կամ կրկնակի սեղմումը արձակում է `ChosenEvent`՝ տարրով, որը Python կեսին հասնում է որպես `on_files_chosen` և `on_dirs_chosen`։ Վահանակը հետևում է այն ամենին, ինչ ծրագիրը դնում է իր `item`-ում։ [FileDialog](file-dialog.md)-ը այս ամենն է՝ իրար միացված։

## Python-ում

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

Ծրագիրը սովորաբար իրական թղթապանակ է կարդում `scan(directory, wildcard, hidden)`-ով, որը պատասխանում է երկու կեսերով. դիմակին (wildcard) համապատասխանող ֆայլերը՝ ըստ անվան, և թղթապանակները՝ `..`-ով առաջինը։ Այն սպասում է սկավառակին, ուստի կարդացեք այն առանձին հոսքում (thread), ինչպես անում է `FileDialog`-ը [`Background`](../../../reference/navml/background.md#background)-ի միջոցով.

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `items` | `[]` | Ցուցակված `FileItem`-երը. լրացրեք այն `show()`-ով։ |
| `search` | `""` | Ինչ է մուտքագրվել ցուցակում որոնելու համար։ |
| `framed`, `cursor`, `page_keys` | | Ինչպես [ListViewer](list-viewer.md)-ինը։ |

`FileItem(name, is_dir, size=0, mtime=0.0)`-ն այն է, ինչ պահում է ցուցակը և ցույց է տալիս վահանակը։

`FileInfoPane`.

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `path` | `""` | Առաջին տողը. ցուցակված թղթապանակը և դիմակը։ |
| `item` | `None` | Երկրորդ տողում նկարագրված տարրը. անուն, չափ կամ *Թղթապանակ*, ամսաթիվ։ |
| `name_width` | `12` | Անվան սյունակի լայնությունը. ցուցակված ամենաերկար անունը, առնվազն տասներկու։ |

Թե ինչպես է վահանակը գրում ամսաթիվը, որոշում է `FileInfoPane.stamp`-ը՝ վայրկյանների ֆունկցիա (`DD-MM-YY HH:MM`, եթե հավելվածը այն չի փոխարինում դասի վրա)։

## Իրադարձություններ և ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Մուտքագրում | Անցնում է այդպես սկսվող առաջին տարրին՝ անկախ մեծատառ/փոքրատառից. տառը, որով ոչինչ չի սկսվում, անտեսվում է |
| Backspace | Հետ է վերցնում որոնված վերջին տառը |
| Up, Down, PgUp, PgDn, Home, End | Տեղաշարժվում է, ինչպես ցուցակում, և որոնումը սկսում նորից |
| Enter, կրկնակի սեղմում | Արձակում է `ChosenEvent(item)` (`on_chosen` կամ ծնողի վրա `on_<id>_chosen`) |

## Տե՛ս նաև

- [`FileList` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
