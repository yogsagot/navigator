<!-- source: 2693d2f09389 -->
# Timer

Ένα αόρατο widget που εγείρει ένα `TimerEvent` κάθε `interval` χιλιοστά του δευτερολέπτου, για να το χειριστεί ως
`on_timer` ό,τι το περιέχει. Δεν σχεδιάζει τίποτα και δεν πιάνει χώρο: βάλτε το σε ένα δέντρο και χτυπά όσο είναι
προσαρτημένο.

![Ένας διάλογος που λέει ότι κλείνει σε 10 δευτερόλεπτα, με το κείμενό του να ενημερώνεται από ένα χρονόμετρο](../../en/widgets/shots/timer.svg)

## Σε σήμανση

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

Το χρονόμετρο αλλάζει μια ιδιότητα, και το κείμενο που είναι συνδεδεμένο μαζί της ακολουθεί. Μια γραμμή `on_timer:`
στη σήμανση είναι μια εντολή που εκτελείται σε κάθε χτύπο· για να ονομάσετε μια μέθοδο αντί γι' αυτό, δώστε στο
χρονόμετρο ένα `id` και γράψτε `on_<id>_timer` στο μισό γραμμένο με το χέρι.

## Σε Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

Ένα `TimerEvent` ταξιδεύει προς τα έξω από το χρονόμετρο όπως κάθε συμβάν που εκπέμπεται, οπότε το παίρνει το
πλησιέστερο widget με `on_timer`· επιστρέψτε `True` για να δηλώσετε ότι το χειριστήκατε. Ένας χτύπος παραδίδεται μέσω
της ουράς συμβάντων, οπότε ο χειριστής εκτελείται σε μια δέσμη όπως ο χειριστής ενός πλήκτρου, και ό,τι αλλάζει
σχεδιάζεται στο επόμενο καρέ.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `interval` | `1000` | Χιλιοστά του δευτερολέπτου ανάμεσα στα συμβάντα. Το `0` ή λιγότερο το σταματά· μια αλλαγή ξεκινά ξανά τη μέτρηση. |

| Συμβάν | Χειριστής | Μεταφέρει |
|---|---|---|
| `TimerEvent` | `on_timer` | Τίποτα. |

Μετρά μόνο όσο είναι προσαρτημένο: από τη στιγμή που μπαίνει σε ένα ζωντανό δέντρο, ή από την εκκίνηση της εφαρμογής
για ένα δέντρο προσαρτημένο νωρίτερα, μέχρι να αφαιρεθεί. Αν ξαναμπεί, ξεκινά νέα μέτρηση. Το ρολόι του είναι το
`call_every` της εφαρμογής· χρησιμοποιήστε το απευθείας για μια επανάληψη που δεν χρειάζεται widget.

## Δείτε επίσης

- [`Timer` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), που γυρίζει με το ίδιο ρολόι
- [Συμβάντα, εντολές και πλήκτρα](../05-events-commands-keys.md) για το πώς ταξιδεύει ένα συμβάν που εκπέμπεται
