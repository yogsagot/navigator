<!-- source: 6b5688c2e2ed -->
# Kutitë e dialogut dhe kontrollet

Një kuti dialogu është një [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): një kuti modale
me kornizë, në qendër të ekranit, me një rresht butonash dhe një përgjigje. Kjo faqe ndërton një të tillë, e ekzekuton
dhe lexon përgjigjen që jep.

## Një kuti dialogu në shënjim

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

- `modal_width`/`modal_height` caktojnë madhësinë e kutisë; klasa bazë e vendos në qendër.
- Pa rreshtin `buttons:`, kutia e dialogut shfaq OK dhe Anulo, poshtë.
- Tab kalon nëpër kontrollet sipas renditjes në pemë, butonat e vetë kutisë së dialogut në fund. Alt+shkronjë arrin
  kontrollin, titulli i të cilit e shënon atë shkronjë me `~`.

## Kontrollet

| Kontrolli | Çfarë mban |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, i mbështjellë me `wrap: True`; nuk merr kurrë fokusin |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | një titull, shkronja `~X~` e të cilit i jep fokusin `link`-ut të tij |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | një rresht teksti, `value`; `password: True` shfaq `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | një `Label`, një `InputLine` dhe një buton historiku opsional në një rresht; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` është një bashkësi bitësh, biti *i* për elementin *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` është indeksi i zgjedhur |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emeton `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` dhe një `cursor` |

Kontrollet me një rresht (`Label`, `InputLine`, `Field`, `StaticText`) janë si parazgjedhje një rresht të larta; mos
shkruani `height: 1` nën to.

### Historiku

`history_id` në një `Field` shton një buton `▐↓▌` që hap rreshtat e shkruar më parë në fushat me atë id. OK e regjistron
rreshtin; Anulo jo. Id-të janë vargje të thjeshta, të përbashkëta mes kutive të dialogut:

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

Një listë fikse në vend të historikut: vendosni `choices` të fushës nga Python (`self.target.choices = ["/", "/tmp"]`).

## Butonat

`buttons:` zgjedh rreshtin që shfaq kutia e dialogut:

| `buttons` | Rreshti | Përgjigjet |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (parazgjedhje) | OK, Anulo | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Anulo, Ndihmë | si më sipër |
| `"yes-no"` | Po, Jo | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Po, Jo, Anulo | `True`, `False`, `None` |
| `"none"` | asgjë | çfarëdo që thonë butonat e vetë kutisë së dialogut |

Butona të tjerë: shkruani `buttons: "none"`, vendosni butonat tuaj në një
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) dhe renditini në `buttons_row`,
që të vijnë të fundit në renditjen e Tab-it.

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

- `default: True` është butoni që shtyp Enter, kudo që të jetë fokusi.
- `command:` e bën butonin të kërkojë një komandë, ashtu si do ta bënte tasti i saj, në vend që të emetojë një klikim.
- `prompt` është mesazhi mbi butonat; shfaqet vetëm kur nuk është bosh.

## Ekzekutimi i një kutie dialogu

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) shfaq kutinë e dialogut dhe
kthen përgjigjen e saj kur ajo mbyllet. **Një trajtues e nis dhe kthehet; nuk e pret kurrë me `await`**, sepse
trajtuesi mban ciklin që do ta vizatonte kutinë e dialogut. `execute()` ngre një përjashtim nëse provoni.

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

Një kuti mesazhi nuk ka nevojë për dokument të vetin:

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

## Një kuti dialogu e ndërtuar në Python, e ekzekutuar pa ekran

E njëjta gjë funksionon pa asnjë shënjim. Fëmijët e një kutie dialogu ruajnë gjeometrinë që u jepet:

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

## Validimi

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) pyetet përpara se OK ta mbyllë kutinë e
dialogut. Ktheni False për ta mbajtur të hapur me atë që shkroi përdoruesi; arsyen thuajeni vetë.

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

Pyetja përpara një mbylljeje (Esc, ikona e mbylljes, një klikim jashtë) bëhet me
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) dhe
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), e njëjta palë që ka një
dritare (shihni [Dritaret dhe menytë](10-windows-and-menus.md#pyetja-përpara-mbylljes)).

Nga Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) e mbyll një kuti
dialogu me atë përgjigje.

## Katër rregulla

- **Një trajtues e nis një kuti dialogu; nuk e pret.** `self.spawn(self.work())`, pastaj
  `await dialog.execute()` brenda `work`.
- **Gjeometria e një kutie dialogu është e lidhur.** Vendosni `modal_width`/`modal_height`, kurrë `width`/`height`:
  një madhësi literale mbishkruhet në ekran të plotë kur shfaqet kutia e dialogut, dhe caktimi mbi lidhjen e klasës
  bazë ngre një përjashtim.
- **Kontrollet e një kutie dialogu të derivuar vijnë pas butonave të klasës bazë në pemë.** `Dialog` i zhvendos
  butonat e vet në fund të renditjes së Tab-it; një kuti dialogu me butonat e vet i rendit ata në `buttons_row`.
- **Efektet shkojnë në `mounted()`, jo në `__init__`**, sepse një kuti dialogu hiqet kur mbyllet dhe kjo i asgjëson
  ato.

## Paraqitjet

Një paraqitje (layout) vendos fëmijët e saj; ata nuk marrin `x`/`y`/`anchors`. Secili fëmijë kërkon hapësirë me
sugjerime stili: `basis` (qeliza), `grow` (pjesa nga ajo që mbetet, 1 si parazgjedhje).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` dhe `StackLayout` ndodhen në `navml/widgets/layout/`.
