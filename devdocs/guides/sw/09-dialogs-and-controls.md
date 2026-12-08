<!-- source: 6b5688c2e2ed -->
# Visanduku vya mazungumzo na vidhibiti

Kisanduku cha mazungumzo ni [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): kisanduku cha modali chenye fremu, kilicho katikati, chenye safu ya vitufe na jibu. Ukurasa huu unajenga kimoja, unakiendesha na kusoma kinachojibu.

## Kisanduku cha mazungumzo katika markup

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

- `modal_width`/`modal_height` huweka ukubwa wa kisanduku; darasa msingi hukiweka katikati.
- Bila mstari wa `buttons:`, kisanduku huonyesha *Sawa* na *Ghairi* chini.
- Tab hupitia vidhibiti kwa mpangilio wa mti, na vitufe vya kisanduku chenyewe mwishoni. Alt+herufi hufikia kidhibiti ambacho maelezo yake huiwekea herufi hiyo alama kwa `~`.

## Vidhibiti

| Kidhibiti | Kinachoshikilia |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, inayofungwa kwenye mistari kwa `wrap: True`; haipati lengo kamwe |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | maelezo ambayo herufi yake ya `~X~` huelekeza lengo kwa `link` yake |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | mstari mmoja wa maandishi, `value`; `password: True` huonyesha `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` na kitufe cha historia cha hiari katika safu moja; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` ni seti ya biti, biti *i* kwa kipengee *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` ni faharasa iliyochaguliwa |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; hutoa `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` na `cursor` |

Vidhibiti vya safu moja (`Label`, `InputLine`, `Field`, `StaticText`) vina urefu wa safu moja kwa chaguo-msingi; usiandike `height: 1` chini yake.

### Historia

`history_id` kwenye `Field` huongeza kitufe cha `▐↓▌` kinachoshusha orodha ya mistari iliyoandikwa awali katika sehemu zenye kitambulisho hicho. *Sawa* huhifadhi mstari; *Ghairi* haihifadhi. Vitambulisho ni mifuatano ya kawaida inayoshirikiwa kati ya visanduku:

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

Orodha isiyobadilika badala ya historia: weka `choices` za sehemu kutoka Python (`self.target.choices = ["/", "/tmp"]`).

## Vitufe

`buttons:` huchagua safu ambayo kisanduku huonyesha:

| `buttons` | Safu | Majibu |
|---|---|---|
| `"ok"` | Sawa | `accept()` |
| `"ok-cancel"` (chaguo-msingi) | Sawa, Ghairi | `accept()`, `None` |
| `"ok-cancel-help"` | Sawa, Ghairi, Usaidizi | kama hapo juu |
| `"yes-no"` | Ndiyo, Hapana | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Ndiyo, Hapana, Ghairi | `True`, `False`, `None` |
| `"none"` | hakuna | chochote ambacho vitufe vya kisanduku chenyewe husema |

Vitufe vingine: andika `buttons: "none"`, weka vitufe vyako ndani ya [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) na uviorodheshe katika `buttons_row`, ili vije mwisho katika mpangilio wa Tab.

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

- `default: True` ni kitufe ambacho Enter hukibonyeza popote lengo lilipo.
- `command:` hufanya kitufe kiombe amri, kama kitufe chake cha kibodi kingefanya, badala ya kutoa mbofyo.
- `prompt` ni ujumbe ulio juu ya vitufe; huonekana tu wakati si tupu.

## Kuendesha kisanduku cha mazungumzo

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) huonyesha kisanduku na kurudisha jibu lake kinapofungwa. **Kishughulikiaji hukianzisha na kurudi; hakikisubiri kamwe (await)**, kwa sababu kishughulikiaji kinashikilia kitanzi ambacho kingechora kisanduku. `execute()` hutupa hitilafu ukijaribu.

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

Kisanduku cha ujumbe hakihitaji hati yake mwenyewe:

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

## Kisanduku cha mazungumzo kilichojengwa kwa Python, kikiendeshwa bila skrini

Hili hufanya kazi vivyo hivyo bila markup yoyote. Watoto wa kisanduku cha mazungumzo hubaki na jiometri waliyopewa:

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

## Uthibitishaji

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) huulizwa kabla *Sawa* haijafunga kisanduku. Rudisha False ili kukiacha wazi pamoja na kile mtumiaji aliandika; eleza sababu wewe mwenyewe.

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

Kuuliza kabla ya kufukuzwa (Esc, ikoni ya kufunga, mbofyo nje) ni [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) na [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), jozi ileile ambayo dirisha linayo (tazama [Madirisha na menyu](10-windows-and-menus.md#kuuliza-kabla-ya-kufunga)).

Kutoka Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) hufunga kisanduku kwa jibu hilo.

## Kanuni nne

- **Kishughulikiaji huanzisha kisanduku cha mazungumzo; hakikisubiri.** `self.spawn(self.work())`, kisha `await dialog.execute()` ndani ya `work`.
- **Jiometri ya kisanduku cha mazungumzo imefungwa (bound).** Weka `modal_width`/`modal_height`, kamwe si `width`/`height`: ukubwa halisi huandikwa upya kuwa skrini nzima kisanduku kinapoonyeshwa, na kuweka thamani juu ya ufungaji wa darasa msingi hutupa hitilafu.
- **Vidhibiti vya kisanduku kilichorithiwa huja baada ya vitufe vya darasa msingi katika mti.** `Dialog` huhamisha vitufe vyake mwenyewe hadi mwisho wa mpangilio wa Tab; kisanduku chenye vitufe vyake mwenyewe huviorodhesha katika `buttons_row`.
- **Athari (effects) huwekwa katika `mounted()`, si `__init__`**, kwa kuwa kisanduku huondolewa kinapofungwa na hilo huziondoa.

## Miundo

Muundo (layout) huweka watoto wake; wao hawachukui `x`/`y`/`anchors`. Kila mtoto huomba nafasi kwa vidokezo vya mtindo: `basis` (seli), `grow` (sehemu ya kilichobaki, 1 kwa chaguo-msingi).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` na `StackLayout` ziko katika `navml/widgets/layout/`.
