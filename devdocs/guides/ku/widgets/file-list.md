<!-- source: cef12f25ee01 -->
# FileList

Yek ji lîsteyên diyaloga pelan, ya pelan an ya peldankan: `TFileList` û `TDirectoryList` ên DOS Navigator. Ew [ListViewer](list-viewer.md)-ek ji tomarên `FileItem` e, navê peldankekê bi `/` diqede, û nivîsandin di wê de digere. Li kêleka wê `FileInfoPane` tê, du rêzên li binê lîsteyên diyaloga pelan ku dibêjin ew li ku ne û nîşanker li ser çi ye.

![Peldank û pel di du lîsteyan de, paneya agahiyan li binê wan "notes.md" rave dike](../../en/widgets/shots/file-list.svg)

## Di nîşankirinê de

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

Lîste ji Python-ê bi `show(items)` têne tije kirin, ku ji jor ve rêz dike û lêgerînê ji nû ve dide destpêkirin. Enter an du tikandin `ChosenEvent`-ê bi hêmanê re dişîne (emit), ku wek `on_files_chosen` û `on_dirs_chosen` digihêje nîvê Python. Pane li pey çi ku bername dixe `item`-a wê diçe. [FileDialog](file-dialog.md) ev hemû bi hev ve girêdayî ye.

## Di Python-ê de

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

Bernameyek bi gelemperî peldankeke rastîn bi `scan(directory, wildcard, hidden)` dixwîne, ku bersiva her du nîvan dide: pelên ku li maskê (wildcard) tên, li gorî navan, û peldank bi `..` pêşî. Ew li benda dîskê dimîne, ji ber vê yekê wê li ser thread-ekê bixwîne, wek ku `FileDialog` bi rêya [`Background`](../../../reference/navml/background.md#background) dike:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `items` | `[]` | `FileItem`-ên ku têne rêz kirin; bi `show()` tije bike. |
| `search` | `""` | Tiştê ku ji bo lêgerîna di lîsteyê de hatiye nivîsandin. |
| `framed`, `cursor`, `page_keys` | | Wek yên [ListViewer](list-viewer.md)-ê. |

`FileItem(name, is_dir, size=0, mtime=0.0)` ew e ku lîsteyek digire û pane nîşan dide.

`FileInfoPane`:

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `path` | `""` | Rêza yekem: peldank û maska ku têne rêz kirin. |
| `item` | `None` | Hêmana ku li ser rêza duyem tê ravekirin: nav, mezinahî an *Peldank*, dîrok. |
| `name_width` | `12` | Firehiya stûna navan: navê herî dirêj ê di lîsteyê de, herî kêm diwanzdeh. |

Pane dîrokekê çawa dinivîse `FileInfoPane.stamp` e, fonksiyoneke çirkeyan (`DD-MM-YY HH:MM`, heke sepan wê li ser class-ê neguherîne).

## Bûyer û bişkojk

| Bişkojk | Çi dike |
|---|---|
| Nivîsandin | Diçe hêmana yekem a ku wiha dest pê dike, tîpên mezin an biçûk; tîpek ku tiştek pê dest pê nake tê paşguh kirin |
| Backspace | Tîpa dawî ya lêgerînê paşve digire |
| Up, Down, PgUp, PgDn, Home, End | Wek di lîsteyekê de diçe, û lêgerînê ji nû ve dide destpêkirin |
| Enter, du tikandin | `ChosenEvent(item)` dişîne (`on_chosen`, an `on_<id>_chosen` li ser dêûbav) |

## Binêre jî

- [`FileList` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
