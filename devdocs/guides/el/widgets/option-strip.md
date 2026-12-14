<!-- source: 0c7682ce2495 -->
# OptionStrip

Μια σειρά από επιλογές ενός παραθύρου, η καθεμία μια σύντομη ετικέτα σε αγκύλες, φωτισμένη όσο είναι ενεργή και
εναλλασσόμενη με ένα κλικ, όπως αυτές του επεξεργαστή και του προβολέα στο κάτω περίγραμμά τους: `═[↩]═[¶]═`. Κάθε
στοιχείο είναι μια εντολή: αν είναι φωτισμένο το λέει η απάντηση `checks` της εντολής, αν είναι γκριζαρισμένο το
λέει η `enables` της, οπότε η λωρίδα και τα μενού δεν μπορούν ποτέ να διαφωνούν.

![Ένα παράθυρο με λωρίδα επιλογών στο κάτω περίγραμμά του, με το Wrap φωτισμένο και το Hidden όχι](../../en/widgets/shots/option-strip.svg)

## Σε σήμανση

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

Τα στοιχεία είναι `OptionItem`, των οποίων οι ετικέτες είναι καλέσιμα αντικείμενα, οπότε δίνονται από το μισό
γραμμένο με το χέρι, μετά τον κατασκευαστή: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Σε Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

Η λωρίδα σχεδιάζει μόνο τα στοιχεία της, τίποτα ανάμεσά τους, οπότε σε ένα περίγραμμα φαίνεται από κάτω η γραμμή
του ίδιου του περιγράμματος. Παίρνει τα χρώματα αυτού μέσα στο οποίο βρίσκεται· το φύλλο στυλ της βιβλιοθήκης δεν
έχει κανόνα που να ξεχωρίζει ένα φωτισμένο στοιχείο από τα υπόλοιπα, οπότε δώστε του έναν εκεί όπου βρίσκεται:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Το Ctrl+W (το πλήκτρο του παραθύρου) και ένα κλικ στο `[Wrap]` εκτελούν την ίδια εντολή, και η λωρίδα φωτίζεται από
την ίδια απάντηση· δεν χρειάζεται να της το πει κανείς.

## Ιδιότητες

| Ιδιότητα | Προεπιλογή | Τι είναι |
|---|---|---|
| `items` | `()` | Τα `OptionItem`, από αριστερά προς τα δεξιά. Αντικαθίστανται, δεν αλλάζουν ποτέ επί τόπου. |
| `target` | `None` | Σε ποιον ανήκουν οι επιλογές: το widget από το οποίο ξεκινά η εντολή ενός κλικ, και του οποίου τα `checks` και `enables` απαντούν. |
| `room` | `0` | Οι διαθέσιμες στήλες· τα στοιχεία που θα τις ξεπερνούσαν παραλείπονται, πρώτα το τελευταίο. |
| `used_width` | υπολογιζόμενη | Όσο πιάνουν τα εμφανιζόμενα στοιχεία, για να συνδεθεί σε αυτό το `width`. |

Ένα `OptionItem(command, label, lit=None, tooltip=None)`:

| Πεδίο | Τι είναι |
|---|---|
| `command` | Η εντολή που εκτελεί ένα κλικ, κλάση ή στιγμιότυπο. |
| `label` | Ένα καλέσιμο αντικείμενο που δίνει το κείμενο ανάμεσα στις αγκύλες· το `""` παραλείπει προς το παρόν το στοιχείο. |
| `lit` | Ένα καλέσιμο αντικείμενο που παρακάμπτει το `checks` της εντολής: φωτισμένο για μια τιμή αντί για διακόπτη. |
| `tooltip` | Ένα καλέσιμο αντικείμενο που λέει τι είναι το στοιχείο· το πλήκτρο που είναι δεμένο στην εντολή του προστίθεται μετά. |

Το `option_label(word, (unicode, nerd), glyphs)` επιλέγει ένα σύμβολο που μπορεί να σχεδιάσει το επίπεδο γλυφών του
τερματικού, αλλιώς τη λέξη. Το τμήμα `::item` παίρνει τις καταστάσεις `:checked` (ενεργό) και `:disabled` (η εντολή
του δεν μπορεί να εκτελεστεί).

## Δείτε επίσης

- [`OptionStrip` στην αναφορά βιβλιοθήκης](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), στο περίγραμμα του οποίου βρίσκεται συνήθως
- [Συμβάντα, εντολές και πλήκτρα](../05-events-commands-keys.md) για τα `checks` και `enables`
