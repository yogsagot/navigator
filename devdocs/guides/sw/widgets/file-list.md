<!-- source: cef12f25ee01 -->
# FileList

Mojawapo ya orodha za kisanduku cha faili, faili zake au folda zake: `TFileList` na `TDirectoryList` za DOS Navigator. Ni [ListViewer](list-viewer.md) ya rekodi za `FileItem`, jina la folda likiishia kwa `/`, na kuandika huitafuta. Kando yake huenda `FileInfoPane`, mistari miwili chini ya orodha za kisanduku cha faili inayosema ziko wapi na kishale kiko juu ya nini.

![Folda na faili katika orodha mbili, kidirisha cha taarifa chini yake kikielezea "notes.md"](../../en/widgets/shots/file-list.svg)

## Katika markup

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

Orodha hujazwa kutoka Python kwa `show(items)`, ambayo huorodhesha kuanzia juu na kuanza utafutaji upya. Enter au kubofya mara mbili hutoa `ChosenEvent` pamoja na kipengee, kinachofika kwenye nusu ya Python kama `on_files_chosen` na `on_dirs_chosen`. Kidirisha hufuata chochote ambacho programu huweka katika `item` yake. [FileDialog](file-dialog.md) ni haya yote yakiwa yameunganishwa.

## Katika Python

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

Kwa kawaida programu husoma folda halisi kwa `scan(directory, wildcard, hidden)`, ambayo hujibu nusu zote mbili: faili zinazolingana na kibadala, kwa jina, na folda zikiwa na `..` kwanza. Husubiri diski, kwa hiyo isome kwenye uzi (thread), kama `FileDialog` inavyofanya kupitia [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `items` | `[]` | `FileItem` zilizoorodheshwa; ijaze kwa `show()`. |
| `search` | `""` | Kilichoandikwa ili kutafuta orodha. |
| `framed`, `cursor`, `page_keys` | | Kama za [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` ndicho ambacho orodha hushikilia na kidirisha huonyesha.

`FileInfoPane`:

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `path` | `""` | Mstari wa kwanza: folda na kibadala kilichoorodheshwa. |
| `item` | `None` | Kipengee kinachoelezwa kwenye mstari wa pili: jina, ukubwa au *Folda*, tarehe. |
| `name_width` | `12` | Upana wa safuwima ya jina: jina refu zaidi lililoorodheshwa, angalau kumi na mbili. |

Jinsi kidirisha kinavyoandika tarehe ni `FileInfoPane.stamp`, kitendakazi cha sekunde (`DD-MM-YY HH:MM` isipokuwa programu ikiibadilisha kwenye darasa).

## Matukio na vitufe

| Kitufe | Hufanya nini |
|---|---|
| Kuandika | Huhamia kipengee cha kwanza kinachoanza hivyo, kwa herufi kubwa au ndogo; herufi ambayo hakuna kinachoanza nayo hupuuzwa |
| Backspace | Huondoa herufi ya mwisho iliyotafutwa |
| Up, Down, PgUp, PgDn, Home, End | Husogeza, kama katika orodha, na kuanza utafutaji upya |
| Enter, kubofya mara mbili | Hutoa `ChosenEvent(item)` (`on_chosen`, au `on_<id>_chosen` kwenye mzazi) |

## Tazama pia

- [`FileList` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
