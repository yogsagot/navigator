<!-- source: cef12f25ee01 -->
# FileList

Fitxategi-elkarrizketa-koadro baten zerrendetako bat, haren fitxategiena edo haren karpetena: DOS Navigator-en
`TFileList` eta `TDirectoryList`. `FileItem` erregistroen [ListViewer](list-viewer.md) bat da, karpeta baten izena `/`
ikurrarekin amaitzen da, eta idazteak zerrendan bilatzen du. Haren ondoan `FileInfoPane` doa, fitxategi-elkarrizketa-koadro
baten zerrenden azpiko bi lerroak, non dauden eta kurtsorea zeren gainean dagoen esaten dutenak.

![Karpetak eta fitxategiak bi zerrendatan, eta haien azpiko informazio-panela "notes.md" deskribatzen](../../en/widgets/shots/file-list.svg)

## Markaketan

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

Zerrendak Pythonetik betetzen dira `show(items)` metodoarekin, zeinak goitik zerrendatzen duen eta bilaketa berriro
hasten duen. Enter teklak edo klik bikoitz batek `ChosenEvent` igortzen du elementuarekin, eta Python-erdira
`on_files_chosen` eta `on_dirs_chosen` gisa iristen da. Panelak programak bere `item` propietatean jartzen duena
jarraitzen du. [FileDialog](file-dialog.md) hau guztia elkarrekin lotuta da.

## Pythonen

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

Programa batek normalean benetako karpeta bat irakurtzen du `scan(directory, wildcard, hidden)` funtzioarekin, zeinak
bi erdiak erantzuten dituen: komodinarekin bat datozen fitxategiak, izenaren arabera, eta karpetak, `..` lehena dela.
Diskoaren zain geratzen da; beraz, irakurri hari batean, `FileDialog` widgetak
[`Background`](../../../reference/navml/background.md#background) bidez egiten duen bezala:

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `items` | `[]` | Zerrendatutako `FileItem` erregistroak; bete `show()` metodoarekin. |
| `search` | `""` | Zerrendan bilatzeko idatzi dena. |
| `framed`, `cursor`, `page_keys` | | [ListViewer](list-viewer.md) widgetarenak bezala. |

`FileItem(name, is_dir, size=0, mtime=0.0)` zerrenda batek gordetzen duena eta panelak erakusten duena da.

`FileInfoPane`:

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `path` | `""` | Lehen lerroa: zerrendatutako karpeta eta komodina. |
| `item` | `None` | Bigarren lerroan deskribatutako sarrera: izena, tamaina edo *Karpeta*, data. |
| `name_width` | `12` | Izen-zutabearen zabalera: zerrendatutako izenik luzeena, gutxienez hamabi. |

Panelak data nola idazten duen `FileInfoPane.stamp` funtzioak zehazten du, segundoen funtzio bat (`DD-MM-YY HH:MM`,
aplikazioak klasean ordezkatzen ez badu).

## Gertaerak eta teklak

| Tekla | Zer egiten duen |
|---|---|
| Idaztea | Horrela hasten den lehen sarrerara mugitzen da, maiuskula zein minuskula; ezer hasten ez den letra bat ez da kontuan hartzen |
| Backspace | Bilatutako azken letra kentzen du |
| Up, Down, PgUp, PgDn, Home, End | Mugitzen da, zerrenda batean bezala, eta bilaketa berriro hasten du |
| Enter, klik bikoitz bat | `ChosenEvent(item)` igortzen du (`on_chosen`, edo `on_<id>_chosen` gurasoan) |

## Ikusi hauek ere

- [`FileList` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
