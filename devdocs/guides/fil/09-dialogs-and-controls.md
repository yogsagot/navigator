<!-- source: 6b5688c2e2ed -->
# Mga dialog at control

Ang dialog ay isang [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): isang modal na box na may
frame at nasa gitna, na may hilera ng mga button at isang sagot. Gumagawa ang pahinang ito ng isa, pinapatakbo ito at
binabasa ang isinasagot nito.

## Dialog sa markup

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

- Itinatakda ng `modal_width`/`modal_height` ang laki ng box; ang base class ang naglalagay nito sa gitna.
- Kapag walang linyang `buttons:`, ipinapakita ng dialog ang OK at Kansela sa ibaba.
- Dinaraanan ng Tab ang mga control ayon sa pagkakasunod sa tree, at huli ang sariling mga button ng dialog. Inaabot
  ng Alt+titik ang control na ang caption ay nagmamarka ng titik na iyon gamit ang `~`.

## Mga control

| Control | Ang hawak nito |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, nakabalot kapag `wrap: True`; hindi kailanman nakakakuha ng focus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | caption na ang titik na `~X~` ay nagbibigay ng focus sa `link` nito |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | isang linya ng teksto, `value`; ipinapakita ng `password: True` ang `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | isang `Label`, isang `InputLine` at opsyonal na button ng kasaysayan sa isang hilera; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; ang `value` ay isang bit set, bit *i* para sa item *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; ang `value` ay ang index na pinili |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; nag-e-emit ng `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` at isang `cursor` |

Isang hilera ang taas ng mga control na pang-isang hilera (`Label`, `InputLine`, `Field`, `StaticText`) bilang default;
huwag isulat ang `height: 1` sa ilalim nila.

### Kasaysayan

Nagdaragdag ang `history_id` sa isang `Field` ng button na `▐↓▌` na nagbubukas ng listahan ng mga linyang na-type
dati sa mga field na may ganoong id. Itinatala ng OK ang linya; hindi ito ginagawa ng Kansela. Ang mga id ay mga
simpleng string na pinagsasaluhan ng mga dialog:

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

Isang nakapirming listahan sa halip na kasaysayan: itakda ang `choices` ng field mula sa Python
(`self.target.choices = ["/", "/tmp"]`).

## Mga button

Pinipili ng `buttons:` ang hilerang ipinapakita ng dialog:

| `buttons` | Hilera | Mga sagot |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (default) | OK, Kansela | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Kansela, Tulong | gaya ng nasa itaas |
| `"yes-no"` | Oo, Hindi | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Oo, Hindi, Kansela | `True`, `False`, `None` |
| `"none"` | wala | anumang sabihin ng sariling mga button ng dialog |

Ibang mga button: isulat ang `buttons: "none"`, ilagay ang sarili mong mga button sa isang
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) at ilista ang mga ito sa
`buttons_row`, para huli sila sa tab order.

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

- Ang `default: True` ang button na pinipindot ng Enter saanman naroon ang focus.
- Pinapahiling ng `command:` sa button ang isang utos, gaya ng gagawin ng key nito, sa halip na mag-emit ng click.
- Ang `prompt` ang mensahe sa itaas ng mga button; lumalabas lamang ito habang hindi ito walang laman.

## Pagpapatakbo ng dialog

Ipinapakita ng [`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) ang dialog at
ibinabalik ang sagot nito kapag nagsara ito. **Sinisimulan ito ng handler at bumabalik; hindi nito kailanman ina-await
ito**, dahil hawak ng handler ang loop na magpi-paint sana ng dialog. Nagre-raise ng exception ang `execute()` kapag
sinubukan mo.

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

Hindi kailangan ng message box ng sarili nitong dokumento:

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

## Dialog na ginawa sa Python, pinatakbo nang headless

Gumagana rin ito nang walang anumang markup. Pinananatili ng mga anak ng dialog ang geometry na ibinigay sa kanila:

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

## Validation

Tinatanong ang [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) bago isara ng OK ang
dialog. Ibalik ang False para manatiling bukas ito kasama ang na-type ng user; ikaw mismo ang magsabi kung bakit.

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

Ang pagtatanong bago ang pag-dismiss (Esc, ang close icon, click sa labas) ay ang
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) at
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), ang parehong pares na
mayroon ang window (tingnan ang [Mga window at menu](10-windows-and-menus.md#pagtatanong-bago-magsara)).

Mula sa Python, isinasara ng [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) ang
dialog na may ganoong sagot.

## Apat na tuntunin

- **Sinisimulan ng handler ang dialog; hindi ito naghihintay rito.** `self.spawn(self.work())`, saka
  `await dialog.execute()` sa loob ng `work`.
- **Naka-bind ang geometry ng dialog.** Itakda ang `modal_width`/`modal_height`, hindi kailanman ang `width`/`height`:
  ang literal na laki ay pinapalitan ng buong screen kapag ipinakita ang dialog, at nagre-raise ng exception ang
  pag-assign sa ibabaw ng binding ng base class.
- **Ang mga control ng isang derived na dialog ay sumusunod sa mga button ng base class nito sa tree.** Inililipat ng
  `Dialog` ang sarili nitong mga button sa dulo ng tab order; inililista ng dialog na may sariling mga button ang mga
  ito sa `buttons_row`.
- **Ang mga effect ay inilalagay sa `mounted()`, hindi sa `__init__`**, dahil inaalis ang dialog kapag nagsara ito at
  iyon ang nagdi-dispose sa mga ito.

## Mga layout

Inilalagay ng layout ang mga anak nito; hindi sila kumukuha ng `x`/`y`/`anchors`. Humihingi ng lugar ang bawat anak
gamit ang mga style hint: `basis` (mga cell), `grow` (bahagi ng natitira, 1 bilang default).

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

Nasa `navml/widgets/layout/` ang `HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` at `StackLayout`.
