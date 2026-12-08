<!-- source: 6b5688c2e2ed -->
# Dialogi i vadeiklys

Dialogs ir [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): rūmeits, centrā nūlykts modals lūgs ar pogu rindu i atbiļdi. Itymā lopā tiek izveidots vīns dialogs, tys tiek paleists i nūlaseits, kū tys atbiļd.

## Dialogs īzeimēšonā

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

- `modal_width`/`modal_height` nūsoka lūga lelumu; bazis klase jū nūlik centrā.
- Ja nav rindys `buttons:`, dialogs apakšā ruoda pogys OK i Atceļt.
- Tab īt cauri vadeiklom kūka seceibā, dialoga pošys pogys pādejuos. Alt+burts sasnīdz vadeiklu, kuruos parakstā itys burts ir atzeimāts ar `~`.

## Vadeiklys

| Vadeikla | Kū jei tur |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, kas tiek puorlauzts ar `wrap: True`; nikod nadaboj fokusa |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | paraksts, kura burts `~X~` nūdūd fokusu juo `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | vīna teksta rinda, `value`; `password: True` ruoda `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` i naoblygata vāsturis poga vīnā rindā; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` ir bitu kūpa, bits *i* elementam *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` ir izvielātuo elementa indekss |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emitej `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` i `cursor` |

Vīnys rindys vadeiklys (`Label`, `InputLine`, `Field`, `StaticText`) piec nūklusiejuma ir vīnu rindu augstys; naraksteit jim `height: 1`.

### Vāsture

`history_id` laukam `Field` pīlik pogu `▐↓▌`, kas izmat sarokstu ar rindom, kas agruok īraksteitys ituo id laukūs. OK rindu īraksta vāsturē, Atceļt na. Id ir parostys virknis, kūpeigys vysim dialogim:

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

Fiksāts saroksts vāsturis vītā: īstatit lauka `choices` nu Python (`self.target.choices = ["/", "/tmp"]`).

## Pogys

`buttons:` izvielej, kaidu pogu rindu dialogs ruoda:

| `buttons` | Rinda | Atbiļdis |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (nūklusiejums) | OK, Atceļt | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Atceļt, Paleigs | kai augstuok |
| `"yes-no"` | Jā, Nā | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Jā, Nā, Atceļt | `True`, `False`, `None` |
| `"none"` | nikas | tū, kū soka dialoga pošys pogys |

Cytys pogys: raksteit `buttons: "none"`, īlicit sovys pogys [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) i uzskaitit jūs `buttons_row`, kab tabulacejis seceibā jūs byutu pādejuos.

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

- `default: True` ir poga, kū Enter nūspīž, lai kur byutu fokuss.
- `command:` lik pogai pīprasēt komandu, kai tū dareitu juos tausteņs, a na emitēt klikšķi.
- `prompt` ir viests viersā pogom; tys radzams viņ tod, kod nav tukšs.

## Dialoga paleišona

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) paruoda dialogu i atgrīž juo atbiļdi, kod tys aiztaisuos. **Apstruoduotuojs jū paleid i atsagrīž; tys jū nikod nagaida ar `await`**, deļtuo ka apstruoduotuojs aizjam ciklu, kuram vajadzātu zeimēt dialogu. `execute()` izraisa izjāmumu, ja tū paraudzeit.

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

Viesta lūgam navajag sova dokumenta:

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

## Dialogs, izveidōts Python, paleists bez ekrana

Tys pats dorbojās ari bez nikaidys īzeimēšonys. Dialoga bārni pataur jim dūtū geometreju:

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

## Validaceja

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) tiek vaicuots, pyrma OK aiztaisa dialogu. Atgrīzit False, kab dialogs palyktu attaiseits ar tū, kū lītuotuojs īraksteja; īmeslu pasokit poši.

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

Vaicuošona pyrma aiztaiseišonys bez atbiļdis (Esc, aiztaiseišonys ikona, klikšķs uorpusē) ir [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) i [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), tys pats puors, kas ir lūgam (paskotit [Lūgi i izvieļnis](10-windows-and-menus.md#vaicuošona-pyrma-aiztaiseišonys)).

Nu Python [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) aiztaisa dialogu ar itū atbiļdi.

## Četri nūteikumi

- **Apstruoduotuojs dialogu paleid; tys jū nagaida.** `self.spawn(self.work())`, i tod `await dialog.execute()` īkšā `work`.
- **Dialoga geometreja ir pīsaisteita.** Īstatit `modal_width`/`modal_height`, nikod `width`/`height`: burtiski dūts lelums, dialogu paruodūt, tiek puorraksteits iz vysu ekranu, i pīškieršona puori bazis klasis pīsaistei izraisa izjāmumu.
- **Atvasynuota dialoga vadeiklys kūkā ir aiz bazis klasis pogom.** `Dialog` puorvīto sovys pogys iz tabulacejis seceibys beigom; dialogs ar sovom pogom jūs uzskaita `buttons_row`.
- **Efekti pīder `mounted()`, a na `__init__`**, deļtuo ka dialogs, aiztaisūtīs, tiek nūjimts, i tys jūs likvidej.

## Izkuortuojumi

Izkuortuojums izvieto sovus bārnus; jim nav `x`/`y`/`anchors`. Kotrs bārns pīprosa vītu ar stila nūruodem: `basis` (šyunys), `grow` (daļa nu atlykušuo, piec nūklusiejuma 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` i `StackLayout` atsarūn `navml/widgets/layout/`.
