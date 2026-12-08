<!-- source: 6b5688c2e2ed -->
# Dialoogiaknad ja juhtelemendid

Dialoogiaken on [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): raamitud, keskele paigutatud
modaalne aken nuppude rea ja vastusega. Sellel lehel ehitatakse üks dialoog, käivitatakse see ja loetakse, mida see
vastab.

## Dialoog märgistuses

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

- `modal_width`/`modal_height` määravad akna suuruse; baasklass paigutab selle keskele.
- Kui rida `buttons:` puudub, näitab dialoog all nuppe *OK* ja *Loobu*.
- Tab liigub juhtelementide vahel puu järjekorras, dialoogi enda nupud viimasena. Alt+täht viib juhtelemendini,
  mille pealdis märgib selle tähe `~`-ga.

## Juhtelemendid

| Juhtelement | Mida see hoiab |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, murtakse ridadeks `wrap: True` korral; ei saa kunagi fookust |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | pealdis, mille `~X~`-täht annab fookuse tema `link`-ile |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | üks tekstirida, `value`; `password: True` näitab `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` ja valikuline ajaloonupp ühes reas; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` on bitihulk, bitt *i* kuulub elemendile *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` on valitud indeks |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; saadab `ClickEvent`-i |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` ja `cursor` |

Üherealised juhtelemendid (`Label`, `InputLine`, `Field`, `StaticText`) on vaikimisi ühe rea kõrgused; ärge kirjutage
nende alla `height: 1`.

### Ajalugu

`history_id` välja `Field` juures lisab nupu `▐↓▌`, mis avab sama id-ga väljadele varem sisestatud read. *OK*
salvestab rea, *Loobu* mitte. Id-d on tavalised stringid, mida dialoogid jagavad omavahel:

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

Ajaloo asemel kindel loend: määrake välja `choices` Pythonist (`self.target.choices = ["/", "/tmp"]`).

## Nupud

`buttons:` valib, millist nuppude rida dialoog näitab:

| `buttons` | Rida | Vastused |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (vaikimisi) | OK, Loobu | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Loobu, Abi | nagu eespool |
| `"yes-no"` | Jah, Ei | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Jah, Ei, Loobu | `True`, `False`, `None` |
| `"none"` | mitte midagi | mida iganes dialoogi enda nupud ütlevad |

Muud nupud: kirjutage `buttons: "none"`, pange oma nupud
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) sisse ja loetlege need
`buttons_row`-is, et need tuleksid tabulatsioonijärjekorras viimasena.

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

- `default: True` on nupp, mida Enter vajutab, olenemata sellest, kus on fookus.
- `command:` paneb nupu klõpsusündmuse saatmise asemel käsku küsima, nagu selle klahv teeks.
- `prompt` on teade nuppude kohal; seda näidatakse ainult siis, kui see pole tühi.

## Dialoogi käivitamine

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) näitab dialoogi ja tagastab
selle sulgemisel vastuse. **Käsitleja käivitab selle ja naaseb; ta ei oota seda kunagi (await)**, sest käsitleja
hoiab kinni tsüklit, mis peaks dialoogi joonistama. Kui seda proovite, tõstatab `execute()` erindi.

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

Teatekast ei vaja oma dokumenti:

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

## Pythonis ehitatud dialoog ekraanita (headless)

Sama toimib üldse ilma märgistuseta. Dialoogi lapsed säilitavad neile antud geomeetria:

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

## Valideerimine

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) küsitakse enne, kui *OK* dialoogi
sulgeb. Tagastage False, et jätta see avatuks koos sellega, mida kasutaja sisestas; põhjuse ütlege ise.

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

Enne loobumist (Esc, sulgemisikoon, klõps väljaspool) küsimine käib meetoditega
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) ja
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), sama paar, mis aknal
(vt [Aknad ja menüüd](10-windows-and-menus.md#enne-sulgemist-küsimine)).

Pythonist sulgeb [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) dialoogi selle
vastusega.

## Neli reeglit

- **Käsitleja käivitab dialoogi; ta ei oota seda.** `self.spawn(self.work())`, seejärel `await dialog.execute()`
  meetodi `work` sees.
- **Dialoogi geomeetria on seotud.** Määrake `modal_width`/`modal_height`, mitte kunagi `width`/`height`: literaalne
  suurus kirjutatakse dialoogi näitamisel üle täisekraaniks ning baasklassi sidumise üle omistamine tõstatab erindi.
- **Tuletatud dialoogi juhtelemendid tulevad puus pärast baasklassi nuppe.** `Dialog` viib oma nupud
  tabulatsioonijärjekorra lõppu; omaenda nuppudega dialoog loetleb need `buttons_row`-is.
- **Efektid kuuluvad `mounted()`-i, mitte `__init__`-i**, sest dialoog eemaldatakse sulgemisel ja see hävitab need.

## Paigutused

Paigutus asetab oma lapsed ise; neil pole `x`/`y`/`anchors`. Iga laps küsib ruumi stiilivihjetega: `basis`
(lahtrites), `grow` (osa ülejäävast ruumist, vaikimisi 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` ja `StackLayout` asuvad kataloogis
`navml/widgets/layout/`.
