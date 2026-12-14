<!-- source: 312ba75240ee -->
# Cluster

Ό,τι έχουν κοινό μια στήλη [πλαισίων ελέγχου](check-boxes.md) και μια στήλη [κουμπιών επιλογής](radio-buttons.md), το
`TCluster` του Turbo Vision: ένα [Control](control.md) που σχεδιάζει μόνο του τα στοιχεία του, το καθένα μια λεζάντα
με ένα σημάδι μπροστά, μετακινείται ανάμεσά τους με τα βέλη και απαντά στο γράμμα κάθε στοιχείου. Φτιάξτε υποκλάση
του για μια επιλογή με δικό της κανόνα· τι δείχνει το σημάδι ενός στοιχείου και τι του κάνει το Space είναι όλη η
διαφορά της υποκλάσης.

![Ένας διάλογος όπου μπορούν να επιλεγούν δύο από πέντε υλικά· με δύο επιλεγμένα, τα υπόλοιπα γκριζάρουν](../../en/widgets/shots/cluster.svg)

## Σε σήμανση

Μια υποκλάση γραμμένη σε Python τοποθετείται στη σήμανση όπως τα clusters της βιβλιοθήκης, με τα `items` να
μεταφράζονται όπως τα δικά τους:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

Εισαγάγετε τη δική σας κλάση στη θέση της (`from myapp.picks import Picks`) μόλις βρεθεί σε δικό της άρθρωμα.

## Σε Python

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

Τα υπόλοιπα τα κάνει η βάση: τα βέλη προσπερνούν ένα γκριζαρισμένο στοιχείο, ένα κλικ ή ένα γράμμα δεν το επιλέγει,
και τα σημάδια προέρχονται από την εμφάνιση της εφαρμογής (`[X]`, `(•)` ή κουτάκια). Ένα cluster πιο κοντό από τα
στοιχεία του συνεχίζει σε δεύτερη στήλη.

Ένας επιλογέας τύπου ταιριάζει με το όνομα κλάσης σε όλη την ιεραρχία, οπότε το `Cluster::item:disabled` ήδη γκριζάρει
τα στοιχεία που δεν μπορεί να πάρει· τα χρώματά του είναι δικά του να τα δώσει, εδώ στα χρώματα cluster του
διαλόγου:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Αν κάνετε υποκλάση του `CheckBoxes`, κληρονομείτε και την εμφάνισή του.

## Τι παρακάμπτει μια υποκλάση

| Μέθοδος | Η απάντηση της βάσης | Τι αποφασίζει |
|---|---|---|
| `chosen(index)` | `False` | Αν το στοιχείο είναι ενεργό. |
| `toggle(index)` | τίποτα | Τι κάνει το Space, ένα κλικ ή το γράμμα του στοιχείου. |
| `mark_index(index)` | `1` αν είναι επιλεγμένο, αλλιώς `0` | Ποιο από τα πέντε σημάδια δείχνει: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Οι καταστάσεις με τις οποίες παίρνει στυλ το τμήμα `::mark`. |
| `item_enabled(index)` | το bit του στο `enable_mask` | Αν μπορεί να επιλεγεί. |

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `items` | `[]` | Οι λεζάντες, η καθεμία με προαιρετικό `~letter~`. |
| `value` | `0` | Τι είναι επιλεγμένο· τη σημασία του την ορίζει η υποκλάση (ένα bit ανά στοιχείο, ένας δείκτης). |
| `sel` | `0` | Σε ποιο στοιχείο βρίσκεται το πληκτρολόγιο. Η μετακίνησή του δεν είναι επιλογή. |
| `enable_mask` | `-1` | Ένα bit ανά στοιχείο: ένα μηδενισμένο bit το γκριζάρει. |
| `tooltips` | `[]` | Μία ανά στοιχείο, σε αντιστοιχία με τα `items`· το `""` καταφεύγει στο `tooltip` του cluster. |
| `look` (στυλ) | `auto` | Τα σημάδια: το `auto` ακολουθεί την εφαρμογή, αλλιώς ένα σύνολο κατά όνομα. |

Τμήματα: `::item`, `::mark` και `::shortcut`, με `:selected` (το στοιχείο του πληκτρολογίου όσο έχει την εστίαση) και
`:disabled`. Πλήκτρα: τα Up/Down μετακινούν, τα Left/Right μετακινούν κατά μία στήλη, Home/End, το Space εναλλάσσει.

## Δείτε επίσης

- [`Cluster` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) και [RadioButtons](radio-buttons.md), τα δύο της βιβλιοθήκης
- [Control](control.md), η βάση του
