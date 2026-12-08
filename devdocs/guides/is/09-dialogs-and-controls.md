<!-- source: 6b5688c2e2ed -->
# Svargluggar og stýringar

Svargluggi er [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): innrammaður, miðjaður gluggi
með einkarétt á inntaki (modal), röð hnappa og svar. Á þessari síðu er svargluggi smíðaður, keyrður og svar hans
lesið.

## Svargluggi í ívafi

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

- `modal_width`/`modal_height` ákveða stærð gluggans; grunnklasinn miðjar hann.
- Án línunnar `buttons:` sýnir svarglugginn *Í lagi* og *Hætta við* neðst.
- Tab fer í gegnum stýringarnar í röð trésins, og hnappar svargluggans sjálfs koma síðast. Alt+stafur fer í
  stýringuna sem merkir þann staf með `~` í texta sínum.

## Stýringar

| Stýring | Hvað hún geymir |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, línubrotinn með `wrap: True`; fær aldrei fókus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | texti þar sem stafurinn `~X~` setur fókus á `link` hans |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | ein lína af texta, `value`; `password: True` sýnir `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` og valfrjáls ferilshnappur í einni röð; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` er bitamengi, biti *i* fyrir atriði *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` er vísir valda atriðisins |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; sendir `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` og `cursor` |

Einnar raðar stýringar (`Label`, `InputLine`, `Field`, `StaticText`) eru sjálfgefið ein röð á hæð; skrifaðu ekki
`height: 1` undir þær.

### Ferill

`history_id` á `Field` bætir við hnappnum `▐↓▌`, sem fellir niður þær línur sem áður voru slegnar inn í reiti með
sama auðkenni. *Í lagi* skráir línuna; *Hætta við* gerir það ekki. Auðkennin eru venjulegir strengir, sameiginlegir
öllum svargluggum:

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

Fastur listi í stað ferils: settu `choices` reitsins úr Python (`self.target.choices = ["/", "/tmp"]`).

## Hnappar

`buttons:` velur röðina sem svarglugginn sýnir:

| `buttons` | Röð | Svör |
|---|---|---|
| `"ok"` | Í lagi | `accept()` |
| `"ok-cancel"` (sjálfgefið) | Í lagi, Hætta við | `accept()`, `None` |
| `"ok-cancel-help"` | Í lagi, Hætta við, Hjálp | eins og að ofan |
| `"yes-no"` | Já, Nei | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Já, Nei, Hætta við | `True`, `False`, `None` |
| `"none"` | ekkert | það sem eigin hnappar svargluggans segja |

Aðrir hnappar: skrifaðu `buttons: "none"`, settu þína eigin í
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) og teldu þá upp í `buttons_row`,
svo að þeir komi síðast í röðinni sem Tab fer eftir.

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

- `default: True` er hnappurinn sem Enter ýtir á, hvar sem fókusinn er.
- `command:` lætur hnappinn biðja um skipun, eins og lykill hans myndi gera, í stað þess að senda smell.
- `prompt` eru skilaboðin fyrir ofan hnappana; þau sjást aðeins á meðan þau eru ekki tóm.

## Að keyra svarglugga

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) sýnir svargluggann og skilar
svari hans þegar honum er lokað. **Meðhöndlari ræsir hann og snýr til baka; hann bíður aldrei eftir honum**, því
meðhöndlarinn heldur lykkjunni sem ætti að teikna svargluggann. `execute()` kastar villu ef þú reynir það.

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

Skilaboðagluggi þarf ekkert skjal út af fyrir sig:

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

## Svargluggi smíðaður í Python, keyrður skjálaust

Það sama virkar án nokkurs ívafs. Börn svarglugga halda þeirri staðsetningu og stærð sem þeim er gefin:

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

## Sannprófun

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) er spurð áður en *Í lagi* lokar
svarglugganum. Skilaðu False til að halda honum opnum með því sem notandinn sló inn; segðu sjálfur hvers vegna.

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

Að spyrja áður en glugganum er vísað frá (Esc, lokunartáknið, smellur utan hans) er hlutverk
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) og
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), sama pars og gluggi hefur
(sjá [Gluggar og valmyndir](10-windows-and-menus.md#að-spyrja-áður-en-lokað-er)).

Úr Python lokar [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) svarglugga með því
svari.

## Fjórar reglur

- **Meðhöndlari ræsir svarglugga; hann bíður ekki eftir honum.** `self.spawn(self.work())`, og síðan
  `await dialog.execute()` inni í `work`.
- **Staðsetning og stærð svarglugga eru bundnar.** Settu `modal_width`/`modal_height`, aldrei `width`/`height`: föst
  stærð er yfirskrifuð með öllum skjánum þegar svarglugginn er sýndur, og úthlutun yfir bindingu grunnklasans kastar
  villu.
- **Stýringar afleidds svarglugga koma á eftir hnöppum grunnklasans í trénu.** `Dialog` færir eigin hnappa aftast í
  röðina sem Tab fer eftir; svargluggi með eigin hnappa telur þá upp í `buttons_row`.
- **Áhrifaföll fara í `mounted()`, ekki `__init__`**, því svargluggi er fjarlægður þegar honum er lokað og það fargar
  þeim.

## Uppraðanir

Uppröðun staðsetur börn sín; þau taka hvorki `x`/`y` né `anchors`. Hvert barn biður um pláss með stílvísbendingum:
`basis` (reitir), `grow` (hlutur af því sem eftir er, 1 sjálfgefið).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` og `StackLayout` eru í `navml/widgets/layout/`.
