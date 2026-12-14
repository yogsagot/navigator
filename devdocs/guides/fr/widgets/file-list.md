<!-- source: cef12f25ee01 -->
# FileList

L'une des listes d'une boîte de dialogue de fichiers, ses fichiers ou ses répertoires : les `TFileList` et
`TDirectoryList` de DOS Navigator. C'est un [ListViewer](list-viewer.md) d'enregistrements `FileItem`, le nom d'un
répertoire se terminant par `/`, et la saisie y fait une recherche. À côté se place `FileInfoPane`, les deux lignes
sous les listes d'une boîte de dialogue de fichiers qui disent où elles sont et sur quoi se trouve le curseur.

![Des répertoires et des fichiers dans deux listes, le volet d'informations dessous décrivant « notes.md »](../../en/widgets/shots/file-list.svg)

## En balisage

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

Les listes sont remplies depuis Python avec `show(items)`, qui liste depuis le haut et recommence la recherche à zéro.
Enter ou un double clic émet `ChosenEvent` avec l'élément, qui atteint la moitié Python sous la forme de
`on_files_chosen` et `on_dirs_chosen`. Le volet suit ce que le programme met dans son `item`.
[FileDialog](file-dialog.md), c'est tout cela câblé ensemble.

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

Un programme lit d'ordinaire un vrai répertoire avec `scan(directory, wildcard, hidden)`, qui répond les deux
moitiés : les fichiers correspondant au caractère générique, par nom, et les répertoires avec `..` en premier. Il
attend le disque, lisez-le donc sur un thread, comme le fait `FileDialog` au moyen de
[`Background`](../../../reference/navml/background.md#background) :

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Propriétés

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `items` | `[]` | Les `FileItem` listés ; remplissez-la avec `show()`. |
| `search` | `""` | Ce qui a été saisi pour chercher dans la liste. |
| `framed`, `cursor`, `page_keys` | | Comme ceux de [ListViewer](list-viewer.md). |

`FileItem(name, is_dir, size=0, mtime=0.0)` est ce que contient une liste et ce qu'affiche le volet.

`FileInfoPane` :

| Propriété | Valeur par défaut | Ce que c'est |
|---|---|---|
| `path` | `""` | La première ligne : le répertoire et le caractère générique listés. |
| `item` | `None` | L'entrée décrite sur la deuxième ligne : nom, taille ou *Répertoire*, date. |
| `name_width` | `12` | La largeur de la colonne des noms : le plus long nom listé, au moins douze. |

La manière dont le volet écrit une date est `FileInfoPane.stamp`, une fonction des secondes (`DD-MM-YY HH:MM`, sauf si
l'application la remplace sur la classe).

## Événements et touches

| Touche | Ce qu'elle fait |
|---|---|
| Saisie | Va à la première entrée qui commence ainsi, sans tenir compte de la casse ; une lettre par laquelle rien ne commence est ignorée |
| Backspace | Retire la dernière lettre cherchée |
| Up, Down, PgUp, PgDn, Home, End | Se déplacent, comme dans une liste, et recommencent la recherche à zéro |
| Enter, un double clic | Émettent `ChosenEvent(item)` (`on_chosen`, ou `on_<id>_chosen` sur le parent) |

## Voir aussi

- [`FileList` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
