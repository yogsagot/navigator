<!-- source: f2df04e013b9 -->
# FileDialog

Ένας ολόκληρος διάλογος για να ονομάσετε ένα αρχείο, πληκτρολογώντας το ή επιλέγοντάς το από τον κατάλογο όπου
βρίσκεται: το `TFileDialog` του DOS Navigator. Αποτελείται από μια γραμμή ονόματος με ιστορικό, ένα
[FileList](file-list.md) καταλόγων και ένα αρχείων, μια ζώνη πληροφοριών και τα κουμπιά OK, *Άκυρο* και *Βοήθεια*.
Εκτελέστε το και απαντά με την πλήρη διαδρομή ή με `None`.

![Ο διάλογος αρχείων με τη λίστα του καταλόγου ενός βιβλίου, ο δρομέας στο "notes.md"](../../en/widgets/shots/file-dialog.svg)

## Σε σήμανση

Το `FileDialog` είναι το ίδιο συστατικό σήμανσης, οπότε ένας διάλογος του ίδιου σχήματος είναι ένα έγγραφο που
παράγεται από αυτό. Τα παιδιά του κρατούν τα id τους: `target` (το [Field](field.md) του ονόματος), `dirs` και `files`
(οι λίστες), `info` (η ζώνη πληροφοριών), και `pick`, `abandon` και `helper` (τα κουμπιά).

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

## Σε Python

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

Το παράδειγμα φτιάχνει έναν δικό του κατάλογο, ώστε η εικόνα να είναι ίδια παντού. Ένα πρόγραμμα ονομάζει έναν
πραγματικό:

```python
from navml.widgets.dialog.file_dialog import FileDialog


async def open_file(app) -> None:
    dialog = FileDialog(title="Open file", label="~F~ile name", history_id="open_file",
                        directory="~/book", wildcard="*.md")
    path = await dialog.execute(app)       # a full path as a string, or None
    if path is not None:
        ...
```

Το `execute` αναμένεται (await) από μια εργασία, ποτέ μέσα σε έναν χειριστή: ένας χειριστής το ξεκινά με
`self.spawn(open_file(app))` (το [Dialog](dialog.md) εξηγεί γιατί).

Τι κάνει το OK εξαρτάται από το τι γράφει η γραμμή ονόματος, διαβασμένο σχετικά με τον κατάλογο που εμφανίζεται:

- ένα μοτίβο (`*.txt`) εμφανίζει τον κατάλογο φιλτραρισμένο με αυτό, και ο διάλογος μένει ανοιχτός·
- ένας κατάλογος εμφανίζεται, και ο διάλογος μένει ανοιχτός·
- ένα όνομα σε κατάλογο που υπάρχει κλείνει τον διάλογο με αυτή τη διαδρομή·
- οτιδήποτε άλλο αναφέρεται ως σφάλμα, και η γραμμή πρέπει να πληκτρολογηθεί ξανά.

Όποια λίστα έχει το πληκτρολόγιο βάζει την καταχώρισή της στη γραμμή ονόματος και στη ζώνη πληροφοριών καθώς κινείται ο
δρομέας. Η πλήρης διαδρομή καταγράφεται στο ιστορικό `history_id`, οπότε το `▐↓▌` της γραμμής αναπτύσσει τα αρχεία που
άνοιξαν προηγουμένως.

## Κατασκευαστής

| Λέξη-κλειδί | Προεπιλογή | Τι είναι |
|---|---|---|
| `title` | `"Open file"` | Ο τίτλος του περιγράμματος. |
| `label` | `"~N~ame"` | Πώς λέγεται η γραμμή ονόματος. |
| `history_id` | `""` | Το ιστορικό όπου καταγράφεται η πλήρης διαδρομή· το `▐↓▌` της γραμμής το αναπτύσσει. |
| `directory` | ο τρέχων | Ο κατάλογος που εμφανίζεται πρώτος. |
| `wildcard` | `"*"` | Ποια αρχεία εμφανίζονται. |
| `hidden` | `False` | Αν εμφανίζονται τα ονόματα που ξεκινούν με τελεία. |
| `ok_text` | `"O~K~"` | Η λεζάντα του κουμπιού OK (*Άνοιγμα*, *Αποθήκευση*). |
| `unlisted` | `None` | Ένα μέρος που αυτός ο διάλογος δεν μπορεί να εμφανίσει (η μονάδα ενός άλλου προγράμματος): οι λίστες μένουν κενές και η γραμμή γίνεται δεκτή όπως πληκτρολογήθηκε. |

Μετά την κατασκευή, τα `directory` και `wildcard` είναι αυτό που εμφανίζεται, και το `file_name()` είναι η γραμμή ως
πλήρης διαδρομή.

## Πλήκτρα

| Πλήκτρο | Τι κάνει |
|---|---|
| Enter, ή διπλό κλικ σε μια λίστα | OK |
| Tab, Shift+Tab | Το επόμενο ή το προηγούμενο στοιχείο ελέγχου· μια κενή λίστα *Αρχεία* παραλείπεται |
| Left, Right | Το προηγούμενο ή το επόμενο στοιχείο ελέγχου, εκτός όσο η γραμμή ονόματος έχει το πληκτρολόγιο |
| Down στη γραμμή ονόματος | Αναπτύσσει το ιστορικό της |
| Πληκτρολόγηση σε μια λίστα | Αναζήτηση σε αυτήν ([FileList](file-list.md)) |
| F1, *Βοήθεια* | Η εντολή `Help`, για να τη χειριστεί η εφαρμογή |

## Δείτε επίσης

- [`FileDialog` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/file_dialog/file_dialog.md#filedialog)
- [FileList](file-list.md), [HistoryList](history-list.md), [Dialog](dialog.md)
- [Διάλογοι και στοιχεία ελέγχου](../09-dialogs-and-controls.md)
