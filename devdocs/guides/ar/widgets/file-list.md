<!-- source: cef12f25ee01 -->
# FileList

إحدى قائمتي مربع حوار الملفات، ملفاته أو مجلداته: `TFileList` و`TDirectoryList` في DOS Navigator. هي [ListViewer](list-viewer.md) من سجلات `FileItem`، وينتهي اسم المجلد فيها بـ `/`، والكتابة تبحث فيها. وبجانبها `FileInfoPane`، السطران تحت قائمتي مربع حوار الملفات اللذان يقولان أين هما وعلامَ المؤشر.

![مجلدات وملفات في قائمتين، وتحتهما لوحة المعلومات تصف "notes.md"](../../en/widgets/shots/file-list.svg)

## في الترميز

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

تُملأ القائمتان من Python بـ `show(items)`، الذي يسرد من الأعلى ويبدأ البحث من جديد. يُطلق Enter أو النقر المزدوج `ChosenEvent` مع العنصر، فيصل إلى نصف Python على هيئة `on_files_chosen` و`on_dirs_chosen`. وتتبع اللوحة ما يضعه البرنامج في `item` الخاص بها. و[FileDialog](file-dialog.md) هو كل هذا موصولا.

## في Python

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

يقرأ البرنامج عادة مجلدا حقيقيا بـ `scan(directory, wildcard, hidden)`، الذي يجيب بالنصفين: الملفات المطابقة للقناع، مرتبة بالاسم، والمجلدات و`..` أولها. وهو ينتظر القرص، فاقرأه في خيط، كما يفعل `FileDialog` عبر [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## الخصائص

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `items` | `[]` | عناصر `FileItem` المسرودة؛ املأها بـ `show()`. |
| `search` | `""` | ما كُتب للبحث في القائمة. |
| `framed`، `cursor`، `page_keys` | | كما في [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` هو ما تحمله القائمة وتعرضه اللوحة.

`FileInfoPane`:

| الخاصية | القيمة الافتراضية | ما هي |
|---|---|---|
| `path` | `""` | السطر الأول: المجلد والقناع المسرودان. |
| `item` | `None` | العنصر الموصوف في السطر الثاني: الاسم، والحجم أو *مجلد*، والتاريخ. |
| `name_width` | `12` | عرض عمود الاسم: أطول اسم مسرود، واثنا عشر على الأقل. |

كيف تكتب اللوحة التاريخ هو `FileInfoPane.stamp`، دالة في الثواني (`DD-MM-YY HH:MM` ما لم يستبدلها التطبيق على الصنف).

## الأحداث والمفاتيح

| المفتاح | ما يفعله |
|---|---|
| الكتابة | الانتقال إلى أول عنصر يبدأ بها، بأي حالة أحرف؛ والحرف الذي لا يبدأ به شيء يُتجاهل |
| Backspace | التراجع عن آخر حرف بُحث عنه |
| Up، Down، PgUp، PgDn، Home، End | التنقل، كما في القائمة، وبدء البحث من جديد |
| Enter، النقر المزدوج | إطلاق `ChosenEvent(item)` (`on_chosen`، أو `on_<id>_chosen` على الأب) |

## انظر أيضا

- [`FileList` في مرجع المكتبة](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md)، [ListViewer](list-viewer.md)
- [مربعات الحوار وعناصر التحكم](../09-dialogs-and-controls.md)
