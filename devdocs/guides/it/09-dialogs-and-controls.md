<!-- source: 6b5688c2e2ed -->
# Finestre di dialogo e controlli

Una finestra di dialogo è un [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): un riquadro
modale, con cornice e centrato, con una fila di pulsanti e una risposta. Questa pagina ne costruisce una, la esegue e
legge che cosa risponde.

## Una finestra di dialogo in markup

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

- `modal_width`/`modal_height` danno la dimensione al riquadro; la classe base lo centra.
- Senza una riga `buttons:` il dialogo mostra OK e Annulla, in basso.
- Tab percorre i controlli nell'ordine dell'albero, per ultimi i pulsanti del dialogo stesso. Alt+lettera raggiunge il
  controllo la cui etichetta marca quella lettera con `~`.

## Controlli

| Controllo | Che cosa contiene |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, mandato a capo con `wrap: True`; non riceve mai il focus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | un'etichetta la cui lettera `~X~` dà il focus al suo `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | una riga di testo, `value`; `password: True` mostra `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | un `Label`, un `InputLine` e un pulsante della cronologia facoltativo in fila; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` è un insieme di bit, il bit *i* per la voce *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` è l'indice scelto |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emette `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` e un `cursor` |

I controlli di una riga (`Label`, `InputLine`, `Field`, `StaticText`) sono alti una riga per impostazione predefinita;
non scrivere `height: 1` sotto di essi.

### Cronologia

`history_id` su un `Field` aggiunge un pulsante `▐↓▌` che apre l'elenco delle righe digitate prima nei campi con quell'id.
OK registra la riga; Annulla no. Gli id sono semplici stringhe condivise tra i dialoghi:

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

Un elenco fisso al posto di una cronologia: imposta i `choices` del campo da Python
(`self.target.choices = ["/", "/tmp"]`).

## Pulsanti

`buttons:` sceglie la fila che il dialogo mostra:

| `buttons` | Fila | Risposte |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (predefinito) | OK, Annulla | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Annulla, Guida | come sopra |
| `"yes-no"` | Sì, No | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Sì, No, Annulla | `True`, `False`, `None` |
| `"none"` | niente | ciò che dicono i pulsanti propri del dialogo |

Altri pulsanti: scrivi `buttons: "none"`, metti i tuoi in un
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) ed elencali in `buttons_row`,
così vengono per ultimi nell'ordine di tabulazione.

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

- `default: True` è il pulsante che Enter preme ovunque si trovi il focus.
- `command:` fa sì che il pulsante richieda un comando, come farebbe il suo tasto, invece di emettere un clic.
- `prompt` è il messaggio sopra i pulsanti; compare solo finché non è vuoto.

## Eseguire una finestra di dialogo

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) mostra il dialogo e ne
restituisce la risposta quando si chiude. **Un gestore lo avvia e ritorna; non lo attende mai**, perché il gestore
occupa il ciclo degli eventi che dovrebbe disegnare il dialogo. `execute()` solleva un'eccezione se ci provi.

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

Una finestra di messaggio non ha bisogno di un documento proprio:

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

## Una finestra di dialogo costruita in Python, eseguita senza schermo

Lo stesso funziona senza alcun markup. I figli di un dialogo mantengono la geometria che ricevono:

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

## Convalida

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) viene chiamato prima che OK chiuda il
dialogo. Restituisci False per tenerlo aperto con ciò che l'utente ha digitato; spiega tu stesso il perché.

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

Chiedere prima di una chiusura (Esc, l'icona di chiusura, un clic all'esterno) è compito di
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) e
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), la stessa coppia che ha
una finestra (vedi [Finestre e menu](10-windows-and-menus.md#chiedere-prima-di-chiudere)).

Da Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) chiude un dialogo con
quella risposta.

## Quattro regole

- **Un gestore avvia una finestra di dialogo; non la attende.** `self.spawn(self.work())`, poi
  `await dialog.execute()` dentro `work`.
- **La geometria di un dialogo è legata da un binding.** Imposta `modal_width`/`modal_height`, mai `width`/`height`:
  una dimensione letterale viene sovrascritta a schermo intero quando il dialogo viene mostrato, e assegnare sopra il
  binding della classe base solleva un'eccezione.
- **I controlli di un dialogo derivato vengono dopo i pulsanti della sua classe base nell'albero.** `Dialog` sposta i
  propri pulsanti alla fine dell'ordine di tabulazione; un dialogo con pulsanti propri li elenca in `buttons_row`.
- **Gli effetti vanno in `mounted()`, non in `__init__`**, perché un dialogo viene rimosso quando si chiude e ciò li
  elimina.

## Layout

Un layout dispone i suoi figli; questi non prendono `x`/`y`/`anchors`. Ogni figlio chiede spazio con suggerimenti di
stile: `basis` (celle), `grow` (quota di ciò che resta, 1 per impostazione predefinita).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` e `StackLayout` si trovano in `navml/widgets/layout/`.
