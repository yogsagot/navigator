<!-- source: 6b5688c2e2ed -->
# Дијалози и контроли

Дијалогот е [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): врамен, центриран, модален
прозорец со ред копчиња и одговор. Оваа страница гради еден дијалог, го извршува и го чита она што тој го одговара.

## Дијалог во јазикот за означување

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

- `modal_width`/`modal_height` ја одредуваат големината на прозорецот; основната класа го центрира.
- Без ред `buttons:` дијалогот ги прикажува OK и *Откажи*, долу.
- Tab минува низ контролите по редоследот во дрвото, а сопствените копчиња на дијалогот се последни. Alt+буква ја
  достигнува контролата чиј наслов ја означува таа буква со `~`.

## Контроли

| Контрола | Што содржи |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, прекршен со `wrap: True`; никогаш не добива фокус |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | наслов чија буква `~X~` го дава фокусот на неговиот `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | еден ред текст, `value`; `password: True` прикажува `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` и незадолжително копче за историја во еден ред; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` е множество битови, битот *i* за ставката *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` е индексот на избраната |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; емитува `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` и `cursor` |

Контролите од еден ред (`Label`, `InputLine`, `Field`, `StaticText`) по основно се високи еден ред; не пишувајте
`height: 1` под нив.

### Историја

`history_id` на `Field` додава копче `▐↓▌` што ги спушта редовите претходно внесени во полиња со тој id. OK го
запишува редот; *Откажи* не. Id-ата се обични низи заеднички за сите дијалози:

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

Фиксна листа наместо историја: поставете го `choices` на полето од Python (`self.target.choices = ["/", "/tmp"]`).

## Копчиња

`buttons:` го избира редот што дијалогот го прикажува:

| `buttons` | Ред | Одговори |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (основно) | OK, Откажи | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Откажи, Помош | како погоре |
| `"yes-no"` | Да, Не | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Да, Не, Откажи | `True`, `False`, `None` |
| `"none"` | ништо | што и да кажат сопствените копчиња на дијалогот |

Други копчиња: напишете `buttons: "none"`, ставете ги вашите во
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) и наведете ги во `buttons_row`, за
да дојдат последни по редоследот на Tab.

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

- `default: True` е копчето што Enter го притиска каде и да е фокусот.
- `command:` прави копчето да бара команда, како што би барал неговиот тастер, наместо да емитува клик.
- `prompt` е пораката над копчињата; се прикажува само додека не е празна.

## Извршување на дијалог

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) го прикажува дијалогот и го
враќа неговиот одговор кога ќе се затвори. **Ракувачот го стартува и се враќа; никогаш не го чека со await**, бидејќи
ракувачот го држи циклусот што би го исцртал дијалогот. `execute()` фрла исклучок ако се обидете.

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

На прозорец со порака не му треба сопствен документ:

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

## Дијалог изграден во Python, извршен без екран

Истото работи и без никакво означување. Децата на дијалогот ја задржуваат геометријата што им е дадена:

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

## Валидација

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) се прашува пред OK да го затвори
дијалогот. Вратете False за да остане отворен со она што корисникот го внел; причината кажете ја самите.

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

Прашувањето пред отфрлање (Esc, иконата за затворање, клик надвор) е
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) и
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), истиот пар што го има и
прозорецот (видете [Прозорци и менија](10-windows-and-menus.md#прашување-пред-затворање)).

Од Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) го затвора дијалогот со
тој одговор.

## Четири правила

- **Ракувачот стартува дијалог; не чека на него.** `self.spawn(self.work())`, а потоа `await dialog.execute()`
  внатре во `work`.
- **Геометријата на дијалогот е врзана.** Поставете `modal_width`/`modal_height`, никогаш `width`/`height`:
  буквалната големина се презапишува на цел екран кога дијалогот ќе се прикаже, а доделувањето врз врзувањето на
  основната класа фрла исклучок.
- **Контролите на изведениот дијалог доаѓаат по копчињата на основната класа во дрвото.** `Dialog` ги поместува
  своите копчиња на крајот од редоследот на Tab; дијалог со сопствени копчиња ги наведува во `buttons_row`.
- **Ефектите одат во `mounted()`, не во `__init__`**, бидејќи дијалогот се отстранува кога ќе се затвори, а тоа ги
  отфрла.

## Распореди

Распоредот ги поставува своите деца; тие не земаат `x`/`y`/`anchors`. Секое дете бара простор со стилски совети:
`basis` (ќелии), `grow` (удел од она што останува, по основно 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` и `StackLayout` се наоѓаат во `navml/widgets/layout/`.
