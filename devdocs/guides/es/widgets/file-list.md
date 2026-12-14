<!-- source: cef12f25ee01 -->
# FileList

Una de las listas de un diálogo de archivos, la de sus archivos o la de sus directorios: el `TFileList` y el
`TDirectoryList` de DOS Navigator. Es un [ListViewer](list-viewer.md) de registros `FileItem`, con el nombre de un
directorio terminado en `/`, y al escribir se busca en ella. A su lado va `FileInfoPane`, las dos líneas bajo las
listas de un diálogo de archivos que dicen dónde están y sobre qué está el cursor.

![Directorios y archivos en dos listas, con el panel de información debajo describiendo "notes.md"](../../en/widgets/shots/file-list.svg)

## En el marcado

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

Las listas se llenan desde Python con `show(items)`, que lista desde arriba y empieza una búsqueda de cero. Enter o un
doble clic emiten `ChosenEvent` con el elemento, que llega a la mitad de Python como `on_files_chosen` y
`on_dirs_chosen`. El panel sigue lo que el programa ponga en su `item`. [FileDialog](file-dialog.md) es todo esto ya
conectado.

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

Un programa suele leer un directorio real con `scan(directory, wildcard, hidden)`, que devuelve ambas mitades: los
archivos que coinciden con el comodín, por nombre, y los directorios con `..` primero. Espera al disco, así que léalo
en un hilo, como hace `FileDialog` mediante [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `items` | `[]` | Los `FileItem` listados; llénelo con `show()`. |
| `search` | `""` | Lo que se ha escrito para buscar en la lista. |
| `framed`, `cursor`, `page_keys` | | Como los de [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` es lo que contiene una lista y muestra el panel.

`FileInfoPane`:

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `path` | `""` | La primera línea: el directorio y el comodín listados. |
| `item` | `None` | La entrada descrita en la segunda línea: nombre, tamaño o *Directorio*, fecha. |
| `name_width` | `12` | El ancho de la columna de nombres: el nombre más largo listado, como mínimo doce. |

Cómo escribe el panel una fecha lo decide `FileInfoPane.stamp`, una función de los segundos (`DD-MM-YY HH:MM` salvo
que la aplicación la sustituya en la clase).

## Eventos y teclas

| Tecla | Qué hace |
|---|---|
| Escribir | Va a la primera entrada que empieza así, en mayúsculas o minúsculas; una letra con la que no empieza nada se ignora |
| Backspace | Retira la última letra buscada |
| Up, Down, PgUp, PgDn, Home, End | Mueven, como en una lista, y empiezan la búsqueda de cero |
| Enter, un doble clic | Emiten `ChosenEvent(item)` (`on_chosen`, u `on_<id>_chosen` en el padre) |

## Véase también

- [`FileList` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
