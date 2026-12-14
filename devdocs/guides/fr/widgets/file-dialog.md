<!-- source: f2df04e013b9 -->
# FileDialog

Une boîte de dialogue complète pour nommer un fichier, saisi ou choisi dans le répertoire où il se trouve : le
`TFileDialog` de DOS Navigator. Elle se compose d'une ligne de nom avec un historique, d'une [FileList](file-list.md)
de répertoires et d'une autre de fichiers, d'un volet d'informations, et des boutons OK, Annuler et Aide. Exécutez-la
et elle répond par le chemin complet, ou par `None`.

![La boîte de dialogue de fichiers listant le répertoire d'un livre, le curseur sur « notes.md »](../../en/widgets/shots/file-dialog.svg)

## En balisage

`FileDialog` est lui-même un composant en balisage : une boîte de dialogue de même forme est donc un document qui en
dérive. Ses enfants gardent leurs id : `target` (le [Field](field.md) du nom), `dirs` et `files` (les listes),
`info` (le volet), et `pick`, `abandon` et `helper` (les boutons).

```nml
from navml.widgets.dialog.file_dialog import FileDialog

#: Save a palette: the same dialog, its button called Save.
SavePaletteDialog(FileDialog):
    title: "Save palette"
```

```python
from navml.widgets.dialog.file_dialog import FileDialog


class SavePaletteDialog(FileDialog):  # the hand-written half
    def __init__(self, **kwargs) -> None:
        super().__init__(label="~F~ile name", wildcard="*.nss", ok_text="~S~ave", **kwargs)
```

## En Python

<!-- shot: 64x21 -->
```python
import os
import tempfile
import time
from pathlib import Path

from navml.widgets.dialog.file_dialog import FileDialog

WHEN = time.mktime((2026, 11, 3, 14, 20, 0, 0, 0, -1))


def example() -> FileDialog:
    with tempfile.TemporaryDirectory() as scratch:
        book = Path(scratch)
        for name in ("drafts", "images"):
            (book / name).mkdir()
        for name, size in (("chapter-1.md", 18_204), ("chapter-2.md", 21_977),
                           ("notes.md", 3_412), ("outline.txt", 960)):
            (book / name).write_bytes(b"x" * size)
            os.utime(book / name, (WHEN, WHEN))
        for name in ("drafts", "images"):
            os.utime(book / name, (WHEN, WHEN))
        # The dialog reads the directory here, in its constructor.
        return FileDialog(title="Open file", label="~F~ile name", history_id="open_file", directory=book)
```

L'exemple crée son propre répertoire pour que l'image soit la même partout. Un programme en nomme un réel :

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

`execute` est attendu depuis une tâche, jamais dans un gestionnaire : un gestionnaire la lance avec
`self.spawn(open_file(app))` ([Dialog](dialog.md) explique pourquoi).

Ce que fait OK dépend de ce que dit la ligne de nom, lue relativement au répertoire listé :

- un caractère générique (`*.txt`) liste le répertoire à travers lui, et la boîte de dialogue reste ouverte ;
- un répertoire est listé, et la boîte de dialogue reste ouverte ;
- un nom dans un répertoire qui existe ferme la boîte de dialogue avec ce chemin ;
- tout le reste est signalé, et la ligne est à saisir de nouveau.

La liste qui a le clavier, quelle qu'elle soit, place son entrée dans la ligne de nom et dans le volet d'informations
à mesure que le curseur se déplace. Le chemin complet est enregistré dans l'historique `history_id`, si bien que le
`▐↓▌` de la ligne fait descendre les fichiers ouverts auparavant.

## Constructeur

| Mot-clé | Valeur par défaut | Ce que c'est |
|---|---|---|
| `title` | `"Open file"` | Le titre du cadre. |
| `label` | `"~N~ame"` | Le nom de la ligne de nom. |
| `history_id` | `""` | L'historique où le chemin complet est enregistré ; le `▐↓▌` de la ligne le fait descendre. |
| `directory` | le répertoire courant | Le répertoire listé en premier. |
| `wildcard` | `"*"` | Les fichiers listés. |
| `hidden` | `False` | Si les noms commençant par un point sont listés. |
| `ok_text` | `"O~K~"` | La légende du bouton OK (*Ouvrir*, *Enregistrer*). |
| `unlisted` | `None` | Un emplacement que cette boîte de dialogue ne peut pas lister (le lecteur d'un autre programme) : les listes restent vides, et la ligne est prise telle que saisie. |

Après la construction, `directory` et `wildcard` sont ce qui est listé, et `file_name()` est la ligne sous forme de
chemin complet.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| Enter, ou un double clic dans une liste | OK |
| Tab, Shift+Tab | Le contrôle suivant ou précédent ; une liste *Fichiers* vide est sautée |
| Left, Right | Le contrôle précédent ou suivant, sauf quand la ligne de nom a le clavier |
| Down dans la ligne de nom | Faire descendre son historique |
| Saisie dans une liste | Y chercher ([FileList](file-list.md)) |
| F1, Aide | La commande `Help`, que l'application traite |

## Voir aussi

- [`FileDialog` dans la référence de la bibliothèque](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Boîtes de dialogue et contrôles](../09-dialogs-and-controls.md)
