<!-- source: a4f4642c6a46 -->
# Η γλώσσα `.nml`

Ένα έγγραφο `.nml` δηλώνει μία κλάση widget: τις ιδιότητές της, τα θυγατρικά της και πώς τοποθετούνται, και αντιδράσεις μίας γραμμής σε συμβάντα. Η μεταγλώττιση (build) το μετατρέπει σε Python (δείτε [Συστατικά](08-components.md)). Η σύνταξη βασίζεται στις εσοχές, όπως του Kivy· το μοντέλο είναι του QML: ένα δέντρο από widget των οποίων οι τιμές ιδιοτήτων είναι εκφράσεις που μένουν πάντα ενημερωμένες.

## Ένα πλήρες έγγραφο

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

Από πάνω προς τα κάτω: εισαγωγές Python, ένα σχόλιο τεκμηρίωσης `#:`, το ριζικό μπλοκ που ονομάζει την κλάση και τη βάση της, μια δηλωμένη ιδιότητα, τρεις γραμμές που ορίζουν ιδιότητες τις οποίες δηλώνει η βάση, και έπειτα τρία θυγατρικά, το καθένα σε δικό του μπλοκ.

## Λεκτικοί κανόνες

- Τα μπλοκ σχηματίζονται με εσοχές, με κενά. Ο χαρακτήρας tab είναι σφάλμα.
- Μια γραμμή που τελειώνει σε `:` χωρίς τίποτα μετά ανοίγει μπλοκ.
- Μια λογική γραμμή συνεχίζεται μόνο όσο μια παρένθεση ή αγκύλη είναι ανοιχτή, όπως στην Python.
- Το `#` αρχίζει σχόλιο μόνο όταν ακολουθεί κενό, το τέλος της γραμμής ή `:`, οπότε το `#1e1e2e` σε ένα μπλοκ `style:` είναι χρώμα.
- Οι γραμμές `#:` ακριβώς πάνω από μια δήλωση, μια γραμμή ιδιότητας ή ένα θυγατρικό είναι η τεκμηρίωσή του. Η γεννήτρια κώδικα τις αντιγράφει στην Python που γράφει.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Εισαγωγές και το ριζικό μπλοκ

Ένα έγγραφο ονομάζει τους τύπους του με συνηθισμένες γραμμές Python `from ... import ...`, που αντιγράφονται αυτούσιες στο παραγόμενο άρθρωμα (module). Τα `import *` και `from __future__` απορρίπτονται.

Η κεφαλή του ριζικού μπλοκ ονομάζει την κλάση. Το `Name(Base):` παράγεται από μια εισαγμένη κλάση· ένα σκέτο `Name:` παράγεται από το [`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Το ριζικό μπλοκ δεν δέχεται `id`: σε κάθε έκφραση είναι το `root`.
- Γράψτε σκέτο `Banner:`, ποτέ `Banner(Widget):`· μια βάση με όνομα πρέπει να είναι εισαγμένη.
- Ο τύπος ενός θυγατρικού πρέπει να κατασκευάζεται χωρίς ορίσματα: ένα θυγατρικό μπλοκ μεταγλωττίζεται σε `Type(parent=self)`.

## Θυγατρικά και id

Μια κεφαλή με κεφαλαίο αρχικό μέσα σε ένα μπλοκ είναι θυγατρικό widget. Ένα `id` το κάνει χαρακτηριστικό της ρίζας, προσβάσιμο από κάθε έκφραση του εγγράφου και από το μισό σε Python.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- Ένα id είναι μοναδικό στο έγγραφο και δεν πρέπει να επισκιάζει ιδιότητα της ρίζας (το `name` είναι το `Widget.name`, οπότε απορρίπτεται).
- Στην Python το θυγατρικό είναι το `prompt.query`.

## Γραμμές ιδιοτήτων

Το `name: expression` ορίζει μια ιδιότητα. Μια έκφραση που διαβάζει οτιδήποτε αντιδραστικό γίνεται **σύνδεση** (binding): υπολογίζεται ξανά κάθε φορά που αλλάζει ό,τι διάβασε.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Τα ονόματα σε μια έκφραση επιλύονται με αυτή τη σειρά:

| Όνομα | Σημαίνει |
|---|---|
| `self` | το widget στο οποίο βρίσκεται η γραμμή |
| `parent` | ο γονέας αυτού του widget |
| `root` | το συστατικό που δηλώνει το έγγραφο |
| μια ιδιότητα του ίδιου του widget (`width`, `text`) | αυτή την ιδιότητα |
| ένα `id` | αυτό το θυγατρικό της ρίζας |
| οτιδήποτε άλλο | μια καθολική ονομασία: ενσωματωμένη (builtin) ή εισαγωγή |

Ένα σκέτο όνομα σημαίνει πρώτα την ιδιότητα του ίδιου του widget: κάτω από ένα `Label`, το `text` είναι η λεζάντα της ετικέτας ακόμη κι αν υπάρχει `id: text`. Γράψτε `root.text` για να φτάσετε στο θυγατρικό.

Μια γραμμή που δεν διαβάζει τίποτα αντιδραστικό είναι απλή ανάθεση (`width: 11`). Μια γραμμή που διαβάζει εισαγμένο άρθρωμα ή αντικείμενο (`SETTINGS.interface.clock`) συνδέεται, αφού αυτό μπορεί να αλλάξει.

## Ορισμός μία φορά: `name = expression`

Το `=` αντί για `:` υπολογίζει την έκφραση μία φορά, όσο κατασκευάζεται το widget, και αναθέτει το αποτέλεσμα. Χρησιμοποιήστε το για ιδιότητα που αργότερα αλλάζει το ίδιο το widget (τη διαδρομή ενός πλαισίου, το ορθογώνιο ενός παραθύρου), κάτι που μια σύνδεση θα απαγόρευε.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Η ανάθεση πάνω σε ενεργή σύνδεση εγείρει εξαίρεση, οπότε μια ιδιότητα που αλλάζει με την πλοήγηση δεν πρέπει να συνδέεται.

## Δηλώσεις

Πέντε γραμμές οδηγιών δηλώνουν στοιχεία στην κλάση της ρίζας. Όλες είναι γραμμές του ριζικού μπλοκ.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- Οι τιμές του `property` είναι εκφράσεις· ο τύπος συνάγεται από την προεπιλογή.
- Οι τιμές του `style_property` είναι τιμές φύλλου στυλ, όχι Python: `auto | none`, `0`, `true`.
- Οι στόχοι του `alias` είναι `id.attribute`, ενός επιπέδου. Μια σύνδεση που ανατίθεται μέσω ψευδωνύμου υπολογίζεται ως προς το widget που ορίζει το ψευδώνυμο.
- Το `class` πρέπει να ονομάζει χαρακτηριστικό που έχει ήδη η βάση, και η τιμή του μπορεί να χρησιμοποιεί μόνο τις εισαγωγές.
- Το `event Submitted` δίνει στην κλάση μια εγγραφή στο `emits` και ένα όνομα χειριστή, `on_submitted`. Ένα συμβάν που στέλνει το μισό σε Python δηλώνεται αντίθετα στην Python, ποτέ και στα δύο.

## Χειριστές

Το `on_<event>: statement` σε ένα widget είναι χειριστής μίας γραμμής. Το μοναδικό του όρισμα είναι το `event`· καταναλώνει πάντα το συμβάν. Επιτρέπεται το `await`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- Μια γραμμή μπορεί να χειρίζεται μόνο συμβάν που στέλνει η κλάση του widget (το `Button` στέλνει `ClickEvent`, άρα `on_click`).
- Οτιδήποτε μεγαλύτερο από μία εντολή είναι μέθοδος στο μισό σε Python, την οποία καλεί η γραμμή.
- Για να ξεκινήσετε έναν διάλογο από χειριστή, παραδώστε τον στο `spawn`: `on_click: root.spawn(root.edit_link())`. Ποτέ μην περιμένετε (await) έναν διάλογο μέσα σε χειριστή.

Κάθε θυγατρικό με `id` παίρνει επίσης μια μέθοδο `on_<id>_<event>` για κάθε συμβάν που στέλνει η κλάση του. Η παραγόμενη δεν κάνει τίποτα· υπερκαλύψτε την στο μισό σε Python:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

Μια ρητή γραμμή `on_click:` σε εκείνο το θυγατρικό αντικαθιστά τη διαδρομή `on_browse_click`.

## Η ενσωματωμένη μορφή θυγατρικού

Η κεφαλή ενός θυγατρικού μπορεί να φέρει τις ιδιότητές του ως ορίσματα με όνομα (keyword arguments). Το καθένα γίνεται η γραμμή ιδιότητας που αντιπροσωπεύει, οπότε το αποτέλεσμα είναι ίδιο με τη μορφή μπλοκ. Μπορεί να ακολουθεί και σώμα.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Δεν επιτρέπονται στην κεφαλή: `id=`, `on_*=` και τα μπλοκ (`style`, `keys`, `anchors`, `when`). Το ριζικό μπλοκ δεν έχει ενσωματωμένη μορφή.

## `style:`

Ένα μπλοκ `style:` σε οποιοδήποτε widget είναι ένα σύνολο δηλώσεων φύλλου στυλ μόνο για εκείνο το widget. Ελέγχεται κατά τη μεταγλώττιση· οι `$variables` επιλύονται όταν εκτελείται το πρόγραμμα. Δείτε [Φύλλα στυλ](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Μόνο στη ρίζα: ο πίνακας πλήκτρων του συστατικού, από περιγραφή πλήκτρου σε εντολή.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

Το `ctrl+k z` είναι συνδυασμός διαδοχικών πλήκτρων (chord): δύο πλήκτρα το ένα μετά το άλλο. Δείτε [Συμβάντα, εντολές και πλήκτρα](05-events-commands-keys.md).

## `commands:`

Μόνο στη ρίζα: οι εντολές που χειρίζεται αυτό το συστατικό, μία πρόταση η καθεμία. Οι γραμμές `enabled:` και `checked:` κάτω από μια εντολή λένε πότε μπορεί να εκτελεστεί και αν ένα μενού τη σημειώνει ως επιλεγμένη.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Κάθε γραμμή μεταγλωττίζεται στη μέθοδο στην οποία παραδίδεται η εντολή (`on_zoom_window`, `on_clear`). Ένας χειριστής που χρειάζεται περισσότερες από μία προτάσεις, ή πρέπει να αρνηθεί την εντολή, μένει στην Python.

## `anchors:`

Πού βρίσκεται ένα widget, εκφρασμένο με ακμές. Η μεταγλώττιση τις μετατρέπει σε συνδέσεις `x`/`y`/`width`/`height`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Κλειδί | Σημαίνει |
|---|---|
| `left`, `top` | απόσταση από την αρχική ακμή του γονέα |
| `right`, `bottom` | απόσταση από την τελική ακμή του γονέα· μόνο του, το widget κρατά το μέγεθός του |
| `after: id + gap`, `below: id + gap` | τόσο πέρα από την τελική ακμή ενός αδελφού |
| `before: id + gap`, `above: id + gap` | τόσο πριν από την αρχική ακμή ενός αδελφού |
| μια αρχή και ένα τέλος στον ίδιο άξονα | τέντωμα ανάμεσά τους |
| `fill: N` | και οι τέσσερις αποστάσεις |
| `center: horizontal`, `vertical`, `both` | στο κέντρο του γονέα |

Μια αγκυρωμένη πλευρά δεν μπορεί να γραφτεί επίσης ως γραμμή ιδιότητας. Τα θυγατρικά μιας διάταξης τα τοποθετεί η διάταξη και δεν δέχονται αγκυρώσεις.

## Μπλοκ `when`

Το `when CONDITION:` περιέχει γραμμές ιδιοτήτων (και το πολύ ένα μπλοκ `anchors:`) που αντικαθιστούν τις αντίστοιχες γραμμές του ίδιου του widget όσο ισχύει η συνθήκη. Κάθε γραμμή που αντικαθιστά πρέπει να είναι γραμμένη και έξω από αυτό.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Πολλά μπλοκ `when`: υπερισχύει το πρώτο του οποίου η συνθήκη ισχύει.

## Δεσμευμένα ονόματα

- Τα `self`, `root`, `parent` και `event` έχουν σημασία σε κάθε έκφραση· κανένα id, ιδιότητα ή εισαγωγή δεν μπορεί να τα πάρει.
- Το `when` είναι λέξη-κλειδί· καμία ιδιότητα ή id δεν μπορεί να λέγεται έτσι.
- Ό,τι γράφει η γεννήτρια για τον εαυτό της αρχίζει με `_`, οπότε κάθε άλλο όνομα είναι ελεύθερο.

## Οι λεζάντες μεταφράζονται

Μια συμβολοσειρά που δίνεται στα `text`, `title`, `label_text`, `items` ή `prompt` μεταφράζεται αυτόματα και ακολουθεί την αλλαγή γλώσσας. Οι συμβολοσειρές άλλων ιδιοτήτων (`key:`, `history_id:`) είναι ονόματα και μένουν όπως γράφτηκαν. Δείτε [Μετάφραση και κείμενο από δεξιά προς τα αριστερά](13-i18n.md).
