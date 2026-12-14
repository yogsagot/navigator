<!-- source: cef12f25ee01 -->
# FileList

Uma das listas de um diálogo de arquivos, a de arquivos ou a de diretórios: o `TFileList` e o `TDirectoryList` do
DOS Navigator. É um [ListViewer](list-viewer.md) de registros `FileItem`, com o nome de um diretório terminando em `/`,
e digitar faz uma busca nele. Ao lado dele fica o `FileInfoPane`, as duas linhas sob as listas de um diálogo de
arquivos que dizem onde elas estão e sobre o que o cursor está.

![Diretórios e arquivos em duas listas, com o painel de informações embaixo descrevendo "notes.md"](../../en/widgets/shots/file-list.svg)

## Na marcação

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

As listas são preenchidas pelo Python com `show(items)`, que lista a partir do topo e recomeça a busca do zero. Enter
ou um clique duplo emite `ChosenEvent` com o item, que chega à metade em Python como `on_files_chosen` e
`on_dirs_chosen`. O painel acompanha o que quer que o programa ponha em seu `item`. O [FileDialog](file-dialog.md) é
tudo isso já conectado.

## Em Python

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

Um programa normalmente lê um diretório real com `scan(directory, wildcard, hidden)`, que responde as duas metades: os
arquivos que casam com o curinga, por nome, e os diretórios com `..` primeiro. Ele espera pelo disco, então leia-o
numa thread, como o `FileDialog` faz por meio do [`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Propriedades

| Propriedade | Padrão | O que é |
|---|---|---|
| `items` | `[]` | Os `FileItem`s listados; preencha com `show()`. |
| `search` | `""` | O que foi digitado para buscar na lista. |
| `framed`, `cursor`, `page_keys` | | Como os do [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` é o que uma lista contém e o painel mostra.

`FileInfoPane`:

| Propriedade | Padrão | O que é |
|---|---|---|
| `path` | `""` | A primeira linha: o diretório e o curinga listados. |
| `item` | `None` | A entrada descrita na segunda linha: nome, tamanho ou *Diretório*, data. |
| `name_width` | `12` | A largura da coluna de nomes: o nome mais longo listado, pelo menos doze. |

O modo como o painel escreve uma data é `FileInfoPane.stamp`, uma função dos segundos (`DD-MM-YY HH:MM`, a menos que
a aplicação a substitua na classe).

## Eventos e teclas

| Tecla | O que faz |
|---|---|
| Digitação | Vai para a primeira entrada que começa assim, em maiúsculas ou minúsculas; uma letra com que nada começa é ignorada |
| Backspace | Desfaz a última letra buscada |
| Up, Down, PgUp, PgDn, Home, End | Movem, como numa lista, e recomeçam a busca do zero |
| Enter, um clique duplo | Emite `ChosenEvent(item)` (`on_chosen`, ou `on_<id>_chosen` no pai) |

## Veja também

- [`FileList` na referência da biblioteca](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Caixas de diálogo e controles](../09-dialogs-and-controls.md)
