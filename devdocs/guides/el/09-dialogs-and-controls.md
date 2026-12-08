<!-- source: 6b5688c2e2ed -->
# Διάλογοι και στοιχεία ελέγχου

Ένας διάλογος είναι ένα [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): ένα πλαίσιο με
περίγραμμα, κεντραρισμένο και αποκλειστικό (modal), με μια σειρά κουμπιών και μια απάντηση. Αυτή η σελίδα φτιάχνει
έναν διάλογο, τον εκτελεί και διαβάζει την απάντησή του.

## Ένας διάλογος σε σήμανση

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```
```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- Τα `modal_width`/`modal_height` ορίζουν το μέγεθος του πλαισίου· η βασική κλάση το κεντράρει.
- Χωρίς γραμμή `buttons:` ο διάλογος εμφανίζει τα OK και Άκυρο, στο κάτω μέρος.
- Το Tab περνά από τα στοιχεία ελέγχου με τη σειρά του δέντρου, και τελευταία τα κουμπιά του ίδιου του διαλόγου. Το
  Alt+γράμμα φτάνει στο στοιχείο ελέγχου του οποίου η λεζάντα σημειώνει αυτό το γράμμα με `~`.

## Στοιχεία ελέγχου

| Στοιχείο ελέγχου | Τι περιέχει |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, με αναδίπλωση όταν `wrap: True`· δεν παίρνει ποτέ εστίαση |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | μια λεζάντα της οποίας το γράμμα `~X~` δίνει εστίαση στο `link` της |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | μία γραμμή κειμένου, `value`· το `password: True` εμφανίζει `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | ένα `Label`, ένα `InputLine` και προαιρετικά ένα κουμπί ιστορικού σε μια σειρά· `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`· το `value` είναι σύνολο bit, το bit *i* για το στοιχείο *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`· το `value` είναι ο δείκτης της επιλογής |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`· εκπέμπει `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` και ένας `cursor` |

Τα στοιχεία ελέγχου μίας γραμμής (`Label`, `InputLine`, `Field`, `StaticText`) έχουν από προεπιλογή ύψος μίας
γραμμής· μη γράφετε `height: 1` κάτω από αυτά.

### Ιστορικό

Το `history_id` σε ένα `Field` προσθέτει ένα κουμπί `▐↓▌` που αναπτύσσει τις γραμμές που πληκτρολογήθηκαν παλαιότερα
σε πεδία με αυτό το id. Το OK καταγράφει τη γραμμή· το Άκυρο όχι. Τα id είναι απλές συμβολοσειρές, κοινές σε όλους
τους διαλόγους:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

Σταθερή λίστα αντί για ιστορικό: ορίστε το `choices` του πεδίου από την Python
(`self.target.choices = ["/", "/tmp"]`).

## Κουμπιά

Το `buttons:` επιλέγει τη σειρά κουμπιών που εμφανίζει ο διάλογος:

| `buttons` | Σειρά | Απαντήσεις |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (προεπιλογή) | OK, Άκυρο | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Άκυρο, Βοήθεια | όπως παραπάνω |
| `"yes-no"` | Ναι, Όχι | `True`, `False`· Esc `None` |
| `"yes-no-cancel"` | Ναι, Όχι, Άκυρο | `True`, `False`, `None` |
| `"none"` | τίποτα | ό,τι πουν τα δικά του κουμπιά του διαλόγου |

Άλλα κουμπιά: γράψτε `buttons: "none"`, βάλτε τα δικά σας σε ένα
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) και απαριθμήστε τα στο
`buttons_row`, ώστε να έρχονται τελευταία στη σειρά του Tab.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- Το `default: True` είναι το κουμπί που πατά το Enter όπου κι αν βρίσκεται η εστίαση.
- Το `command:` κάνει το κουμπί να ζητά μια εντολή, όπως θα έκανε το πλήκτρο της, αντί να εκπέμπει ένα κλικ.
- Το `prompt` είναι το μήνυμα πάνω από τα κουμπιά· εμφανίζεται μόνο όσο δεν είναι κενό.

## Εκτέλεση ενός διαλόγου

Η [`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) εμφανίζει τον διάλογο και
επιστρέφει την απάντησή του όταν κλείσει. **Ένας χειριστής τον ξεκινά και επιστρέφει· δεν τον περιμένει ποτέ με
await**, επειδή ο χειριστής κρατά τον βρόχο που θα σχεδίαζε τον διάλογο. Η `execute()` εγείρει εξαίρεση αν το
επιχειρήσετε.

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

Ένα πλαίσιο μηνύματος δεν χρειάζεται δικό του έγγραφο:

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## Ένας διάλογος φτιαγμένος σε Python, χωρίς οθόνη

Το ίδιο λειτουργεί και χωρίς καθόλου σήμανση. Τα παιδιά ενός διαλόγου κρατούν τη γεωμετρία που τους δίνεται:

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## Επικύρωση

Η [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) ερωτάται πριν το OK κλείσει τον
διάλογο. Επιστρέψτε False για να τον κρατήσετε ανοιχτό με ό,τι πληκτρολόγησε ο χρήστης· εξηγήστε τον λόγο εσείς.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

Η ερώτηση πριν από ένα κλείσιμο (Esc, το εικονίδιο κλεισίματος, ένα κλικ εκτός) γίνεται με τις
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) και
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), το ίδιο ζεύγος που έχει
ένα παράθυρο (βλ. [Παράθυρα και μενού](10-windows-and-menus.md#ερώτηση-πριν-από-το-κλείσιμο)).

Από την Python, η [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) κλείνει έναν
διάλογο με αυτή την απάντηση.

## Τέσσερις κανόνες

- **Ένας χειριστής ξεκινά έναν διάλογο· δεν τον περιμένει.** `self.spawn(self.work())`, και μετά
  `await dialog.execute()` μέσα στη `work`.
- **Η γεωμετρία ενός διαλόγου είναι συνδεδεμένη.** Ορίστε `modal_width`/`modal_height`, ποτέ `width`/`height`: ένα
  σταθερό μέγεθος αντικαθίσταται με πλήρη οθόνη όταν εμφανίζεται ο διάλογος, και η ανάθεση πάνω από τη σύνδεση της
  βασικής κλάσης εγείρει εξαίρεση.
- **Τα στοιχεία ελέγχου ενός παραγόμενου διαλόγου έρχονται μετά τα κουμπιά της βάσης του στο δέντρο.** Το `Dialog`
  μετακινεί τα δικά του κουμπιά στο τέλος της σειράς του Tab· ένας διάλογος με δικά του κουμπιά τα απαριθμεί στο
  `buttons_row`.
- **Τα εφέ μπαίνουν στη `mounted()`, όχι στην `__init__`**, αφού ένας διάλογος αφαιρείται όταν κλείνει και αυτό τα
  καταργεί.

## Διατάξεις

Μια διάταξη τοποθετεί τα παιδιά της· αυτά δεν παίρνουν `x`/`y`/`anchors`. Κάθε παιδί ζητά χώρο με υποδείξεις στυλ:
`basis` (κελιά), `grow` (μερίδιο από ό,τι περισσεύει, 1 από προεπιλογή).

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

Οι `HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` και `StackLayout` βρίσκονται στο
`navml/widgets/layout/`.
