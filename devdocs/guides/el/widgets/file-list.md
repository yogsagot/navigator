<!-- source: cef12f25ee01 -->
# FileList

Μία από τις λίστες ενός διαλόγου αρχείων, των αρχείων του ή των καταλόγων του: τα `TFileList` και `TDirectoryList`
του DOS Navigator. Είναι ένα [ListViewer](list-viewer.md) από εγγραφές `FileItem`, όπου το όνομα ενός καταλόγου
τελειώνει σε `/`, και η πληκτρολόγηση κάνει αναζήτηση σε αυτό. Δίπλα του μπαίνει το `FileInfoPane`, οι δύο γραμμές
κάτω από τις λίστες ενός διαλόγου αρχείων που λένε πού βρίσκονται και σε τι βρίσκεται ο δρομέας.

![Κατάλογοι και αρχεία σε δύο λίστες, με τη ζώνη πληροφοριών από κάτω να περιγράφει το «notes.md»](../../en/widgets/shots/file-list.svg)

## Σε σήμανση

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

Οι λίστες γεμίζουν από την Python με το `show(items)`, που τις παραθέτει από την αρχή και ξεκινά την αναζήτηση από
την αρχή. Το Enter ή ένα διπλό κλικ εκπέμπει το `ChosenEvent` με το στοιχείο, που φτάνει στο μισό της Python ως
`on_files_chosen` και `on_dirs_chosen`. Η ζώνη πληροφοριών ακολουθεί ό,τι βάλει το πρόγραμμα στο `item` της. Το
[FileDialog](file-dialog.md) είναι όλα αυτά συνδεδεμένα μεταξύ τους.

## Σε Python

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

Ένα πρόγραμμα συνήθως διαβάζει έναν πραγματικό κατάλογο με το `scan(directory, wildcard, hidden)`, που επιστρέφει
και τα δύο μισά: τα αρχεία που ταιριάζουν με τον χαρακτήρα μπαλαντέρ, κατά όνομα, και τους καταλόγους με το `..`
πρώτο. Περιμένει τον δίσκο, οπότε διαβάστε το σε νήμα, όπως κάνει το `FileDialog` μέσω του
[`Background`](../../../reference/navml/background.md#background):

```python
from pathlib import Path

from navml.widgets.dialog.file_list import scan

files, dirs = scan(Path.home(), "*.md", hidden=False)
```

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `items` | `[]` | Τα `FileItem` της λίστας· γεμίστε τη με το `show()`. |
| `search` | `""` | Ό,τι έχει πληκτρολογηθεί για αναζήτηση στη λίστα. |
| `framed`, `cursor`, `page_keys` | | Όπως του [ListViewer](list-viewer.md). |

Το `FileItem(name, is_dir, size=0, mtime=0.0)` είναι αυτό που κρατά μια λίστα και δείχνει η ζώνη πληροφοριών.

`FileInfoPane`:

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `path` | `""` | Η πρώτη γραμμή: ο κατάλογος και ο χαρακτήρας μπαλαντέρ που παρατίθενται. |
| `item` | `None` | Η εγγραφή που περιγράφεται στη δεύτερη γραμμή: όνομα, μέγεθος ή *Κατάλογος*, ημερομηνία. |
| `name_width` | `12` | Το πλάτος της στήλης του ονόματος: το μακρύτερο όνομα της λίστας, τουλάχιστον δώδεκα. |

Το πώς γράφει η ζώνη πληροφοριών μια ημερομηνία το ορίζει το `FileInfoPane.stamp`, μια συνάρτηση των δευτερολέπτων
(`DD-MM-YY HH:MM`, εκτός αν η εφαρμογή την αντικαταστήσει στην κλάση).

## Συμβάντα και πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Πληκτρολόγηση | Μετάβαση στην πρώτη εγγραφή που αρχίζει έτσι, με κεφαλαία ή πεζά· ένα γράμμα με το οποίο δεν αρχίζει τίποτα αγνοείται |
| Backspace | Αναιρεί το τελευταίο γράμμα της αναζήτησης |
| Up, Down, PgUp, PgDn, Home, End | Μετακίνηση, όπως σε λίστα, και νέα αρχή της αναζήτησης |
| Enter, διπλό κλικ | Εκπέμπει `ChosenEvent(item)` (`on_chosen`, ή `on_<id>_chosen` στον γονέα) |

## Δείτε επίσης

- [`FileList` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/file_list/file_list.md#filelist)
- [FileDialog](file-dialog.md), [ListViewer](list-viewer.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
