<!-- source: 6b5688c2e2ed -->
# Diyalog û kontrol

Diyalogek [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) e: qutiyeke modal bi çarçove, li
navendê, bi rêzeke bişkojkan û bersivekê. Ev rûpel yekê ava dike, dixebitîne û bersiva wê dixwîne.

## Diyalogek bi nîşankirinê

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

- `modal_width`/`modal_height` mezinahiya qutiyê diyar dikin; class-a bingehîn wê li navendê datîne.
- Bê rêza `buttons:` diyalog bişkojkên *OK* û *Betal* li binî nîşan dide.
- `Tab` bi rêza darê di nav kontrolan (control) re derbas dibe, bişkojkên diyalogê bi xwe herî dawî. `Alt`+tîp diçe ser wê
  kontrolê ku sernavê wê ew tîp bi `~` nîşan kiriye.

## Kontrol

| Kontrol | Çi tê de ye |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, bi `wrap: True` tê pêçan; qet fokusê nagire |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | sernavek ku tîpa wê ya `~X~` fokusê dide `link`-a wê |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | rêzek nivîs, `value`; `password: True` `*` nîşan dide |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` û bişkojkeke dîrokê ya bijarte di rêzekê de; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` komeke bitan e, bita *i* ji bo hêmana *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` îndeksa hilbijartî ye |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` diavêje |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` û `cursor` |

Kontrolên yek-rêzî (`Label`, `InputLine`, `Field`, `StaticText`) bi xwe yek rêz bilind in; li bin wan `height: 1`
nenivîse.

### Dîrok

`history_id` li ser `Field` bişkojkeke `▐↓▌` lê zêde dike, ku rêzên berê di qadên bi heman id-yê de hatine nivîsandin
dadixe. *OK* rêzê tomar dike; *Betal* nake. Id rêzikên sade ne û di navbera diyalogan de tên parvekirin:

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

Li şûna dîrokê lîsteyeke sabît: `choices`-a qadê ji Python-ê bide (`self.target.choices = ["/", "/tmp"]`).

## Bişkojk

`buttons:` hildibijêre ka diyalog kîjan rêzê nîşan dide:

| `buttons` | Rêz | Bersiv |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (pêşdanasîn) | OK, Betal | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Betal, Alîkarî | wekî li jor |
| `"yes-no"` | Erê, Na | `True`, `False`; `Esc` `None` |
| `"yes-no-cancel"` | Erê, Na, Betal | `True`, `False`, `None` |
| `"none"` | tiştek | çi bişkojkên diyalogê bi xwe bibêjin |

Bişkojkên din: `buttons: "none"` binivîse, yên xwe têxe
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)-ekê û wan di `buttons_row` de
binivîse, da ku ew di rêza `Tab`-ê de herî dawî werin.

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

- `default: True` ew bişkojk e ku `Enter` lê dixe, fokus li ku be jî.
- `command:` dike ku bişkojk, wekî bişkojka klavyeyê ya wê, fermanekê bixwaze, li şûna ku tikandinekê biavêje.
- `prompt` peyama li ser bişkojkan e; tenê dema ku ne vala be xuya dike.

## Xebitandina diyalogê

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) diyalogê nîşan dide û dema
ku tê girtin bersiva wê vedigerîne. **Handler (destgirê bûyeran) wê dide destpêkirin û vedigere; qet li benda wê namîne (`await`)**,
ji ber ku handler xeleka ku dê diyalogê xêz bike digire. Heke tu biceribînî, `execute()` îstîsnayekê davêje.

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

Qutiyeke peyamê belgeyeke xwe ya taybet naxwaze:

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

## Diyalogek bi Python-ê hatî avakirin, bê dîmender

Heman tişt bê ti nîşankirinê (markup) jî dixebite. Zarokên diyalogê geometriya ku ji wan re tê dayîn diparêzin:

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

## Piştrastkirin

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) berî ku *OK* diyalogê bigire tê
pirsîn. False vegerîne da ku diyalog bi tiştê ku bikarhêner nivîsandiye vekirî bimîne; sedemê bi xwe bibêje.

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

Pirsîna berî girtinê (`Esc`, îkona girtinê, tikandinek li derve)
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) û
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) e, heman cot ku pace jî
heye (binêre [Pace û menu](10-windows-and-menus.md#pirsîna-berî-girtinê)).

Ji Python-ê, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) diyalogekê bi wê
bersivê digire.

## Çar qayde

- **Handler diyalogekê dide destpêkirin; li benda wê namîne.** `self.spawn(self.work())`, paşê di nav `work` de
  `await dialog.execute()`.
- **Geometriya diyalogê girêdayî ye.** `modal_width`/`modal_height` bide, qet `width`/`height` nede: mezinahiyeke
  bi nirxa rasterast dema ku diyalog tê nîşandan bi tevahiya ekranê tê guhertin, û nirxdayîna li ser girêdana
  class-a bingehîn îstîsnayekê davêje.
- **Kontrolên diyalogeke derivandî di darê de piştî bişkojkên class-a bingehîn tên.** `Dialog` bişkojkên xwe dibe
  dawiya rêza `Tab`-ê; diyalogeke bi bişkojkên xwe wan di `buttons_row` de dinivîse.
- **Bandor (effect) dikevin `mounted()`, ne `__init__`**, ji ber ku diyalog dema tê girtin tê rakirin û ev wan
  ji holê radike.

## Rêzkirin

Rêzkirinek (layout) zarokên xwe bi cih dike; ew `x`/`y`/`anchors` nagirin. Her zarok bi şîretên şêwazê cih dixwaze:
`basis` (xane), `grow` (para ji ya mayî, bi xwe 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` û `StackLayout` di `navml/widgets/layout/` de ne.
