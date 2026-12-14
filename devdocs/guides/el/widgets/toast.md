<!-- source: 4c2eabd8dc21 -->
# Toast

Ένα μήνυμα που περνά: ένα μικρό πλαίσιο με περίγραμμα, μια ειδοποίηση (toast), που λέει ότι κάτι συνέβη, ότι
τελείωσε μια αντιγραφή στο παρασκήνιο, και φεύγει μόνο του μετά από λίγα δευτερόλεπτα ή με ένα κλικ. Δεν παίρνει ποτέ
το πληκτρολόγιο και δεν περιμένει απάντηση· γι' αυτό, χρησιμοποιήστε ένα [Dialog](dialog.md).

![Μια ειδοποίηση με τίτλο Copy που λέει 12 files copied, κάτω δεξιά στην οθόνη](../../en/widgets/shots/toast.svg)

## Σε σήμανση

Μια ειδοποίηση φτιάχνεται όταν κάτι συμβαίνει, οπότε εμφανίζεται από έναν χειριστή αντί να δηλώνεται. Ένα παράθυρο
μπορεί πάντως να της δώσει μια δική της θέση:

```nml
from navml.widgets.toast import Toast

#: A board with a toast pinned to its bottom right, shown while there is news.
Board:
    #: The last thing that happened; "" for nothing.
    property news: ""

    Toast:
        id: note
        visible: root.news != ""
        text: root.news
        title: "News"
        seconds: 0.0
        width: self.natural_width
        height: 3
        x: max(0, parent.width - self.width - 1)
        y: max(0, parent.height - 3)
```

Το `seconds: 0.0` κρατά μια δηλωμένη ειδοποίηση για πάντα. Μια που θα έφευγε μόνη της θα αφαιρούνταν από το δέντρο,
και η σήμανση δεν θα είχε τίποτα να δείξει την επόμενη φορά.

## Σε Python

<!-- shot: 44x8 -->
```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def example() -> Toast:
    toast = Toast("12 files copied", title="Copy", seconds=0.0)  # 0: stays up, for the picture
    toast.height = bind(lambda t: 3)            # bound: the root sizes what it holds unless told
    toast.width = bind(lambda t: t.natural_width)
    toast.x = bind(lambda t: max(0, t.parent.width - t.width - 1) if t.parent else 0)
    toast.y = bind(lambda t: max(0, t.parent.height - t.height) if t.parent else 0)
    return toast
```

Προσθέστε την στο widget πάνω από το οποίο εμφανίζεται, συνήθως τη ρίζα: `app.root.add(toast)`. Το ύψος και το
πλάτος της συνδέονται, δεν ανατίθενται, αλλιώς η διάταξη της ρίζας την κάνει όσο μεγάλη είναι η οθόνη· συνδέστε και
τα `x` και `y` για να μένει σε μια γωνία όταν αλλάζει το μέγεθος. Μετρά τα `seconds` της από τη στιγμή που
προσαρτάται, και αφαιρεί τον εαυτό της όταν περάσουν ή όταν γίνει κλικ πάνω της· δώστε στο `gone` ένα καλέσιμο
αντικείμενο για να το μάθετε, ώστε να κλείσετε το κενό σε μια στοίβα από αυτές:

```python
from navkit.reactive import bind
from navml.widgets.toast import Toast


def show(root, text):
    toast = Toast(text, title="Done")                # five seconds, then gone
    toast.height = bind(lambda t: 3)
    toast.width = bind(lambda t: t.natural_width)
    toast.x, toast.y = 1, 1
    toast.gone = lambda t: print("gone:", t.text)
    return root.add(toast)
```

Το `dismiss()` την απομακρύνει αμέσως.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `text` | `""` | Αυτό που λέει, σε μία γραμμή. |
| `title` | `""` | Στο πάνω άκρο, όπως ο τίτλος ενός παραθύρου. |
| `seconds` | `5.0` (`TOAST_SECONDS`) | Πόσο μένει ορατή· `0.0` ή λιγότερο για μέχρι να γίνει κλικ. Αριθμός κινητής υποδιαστολής: το `seconds=0` απορρίπτεται. |
| `natural_width` | υπολογιζόμενη | Πόσο πλατιά θα ήθελε να είναι: το κείμενο με ένα κενό και το περίγραμμα σε κάθε πλευρά, ή ο χώρος του τίτλου. |
| `gone` | `None` | Καλείται με την ειδοποίηση μόλις φύγει. |

Το ύψος της είναι 3 γραμμές. Ένα αριστερό κλικ πάνω της την απομακρύνει. Τα χρώματά της είναι εκείνα του κανόνα
`Toast` στο φύλλο στυλ, στα θέματα του Navigator τα χρώματα της συμβουλής.

## Δείτε επίσης

- [`Toast` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/toast/toast.md#toast)
- [Tooltip](tooltip.md), το άλλο πλαίσιο που έρχεται και φεύγει μόνο του
- [Dialog](dialog.md) για ένα μήνυμα που περιμένει απάντηση
