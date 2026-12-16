<!-- source: cef12f25ee01 -->
# FileList

Unha das listas dunha caixa de diálogo de ficheiros, a dos seus ficheiros ou a dos seus directorios: o `TFileList` e
o `TDirectoryList` de DOS Navigator. É un [ListViewer](list-viewer.md) de rexistros `FileItem`, co nome dun
directorio rematado en `/`, e teclear busca nel. Xunto a el vai `FileInfoPane`, as dúas liñas baixo as listas dunha
caixa de diálogo de ficheiros que din onde están e sobre que está o cursor.

![Directorios e ficheiros en dúas listas, co panel de información debaixo describindo «notes.md»](../../en/widgets/shots/file-list.svg)

## En marcado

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

As listas énchense desde Python con `show(items)`, que lista desde arriba e comeza unha busca de novo. Enter ou un
dobre clic emite `ChosenEvent` co elemento, que chega á metade en Python como `on_files_chosen` e `on_dirs_chosen`. O
panel segue o que o programa poña no seu `item`. [FileDialog](file-dialog.md) é todo isto xa conectado.

## En Python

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

Un programa adoita ler un directorio real con `scan(directory, wildcard, hidden)`, que responde as dúas metades: os
ficheiros que coinciden co comodín, por nome, e os directorios con `..` en primeiro lugar. Agarda polo disco, así que
léao nun fío, como fai `FileDialog` a través de [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `items` | `[]` | Os `FileItem` listados; énchaa con `show()`. |
| `search` | `""` | O que se tecleou para buscar na lista. |
| `framed`, `cursor`, `page_keys` | | Como os do [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` é o que contén unha lista e mostra o panel.

`FileInfoPane`:

| Propiedade | Por defecto | Que é |
|---|---|---|
| `path` | `""` | A primeira liña: o directorio e o comodín listados. |
| `item` | `None` | A entrada descrita na segunda liña: nome, tamaño ou *Directorio*, data. |
| `name_width` | `12` | A anchura da columna do nome: o nome listado máis longo, polo menos doce. |

Como escribe o panel unha data é `FileInfoPane.stamp`, unha función dos segundos (`DD-MM-YY HH:MM` salvo que a
aplicación a substitúa na clase).

## Eventos e teclas

| Tecla | Que fai |
|---|---|
| Teclear | Vai á primeira entrada que comeza así, en maiúsculas ou minúsculas; unha letra coa que non comeza nada ignórase |
| Backspace | Retira a última letra buscada |
| Up, Down, PgUp, PgDn, Home, End | Moven, como nunha lista, e comezan a busca de novo |
| Enter, un dobre clic | Emite `ChosenEvent(item)` (`on_chosen`, ou `on_<id>_chosen` no pai) |

## Vexa tamén

- [`FileList` na referencia da biblioteca](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
