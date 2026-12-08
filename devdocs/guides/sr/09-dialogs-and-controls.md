<!-- source: 6b5688c2e2ed -->
# Дијалози и контроле

Дијалог је [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): уоквирен, центриран, модалан
оквир са редом дугмади и одговором. Ова страница гради један дијалог, покреће га и чита шта он одговара.

## Дијалог у означавању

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

- `modal_width`/`modal_height` одређују величину оквира; основна класа га центрира.
- Без реда `buttons:` дијалог при дну приказује дугмад OK и *Откажи*.
- Tab пролази кроз контроле редом стабла, а сопствена дугмад дијалога долазе последња. Alt+слово доводи до
  контроле чији натпис то слово означава са `~`.

## Контроле

| Контрола | Шта садржи |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, преломљен по речима уз `wrap: True`; никада не добија фокус |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | натпис чије слово `~X~` даје фокус контроли `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | један ред текста, `value`; `password: True` приказује `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` и необавезно дугме историје у једном реду; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` је скуп битова, бит *i* за ставку *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` је индекс изабране ставке |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; емитује `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` и `cursor` |

Једноредне контроле (`Label`, `InputLine`, `Field`, `StaticText`) подразумевано су високе један ред; не пишите
`height: 1` испод њих.

### Историја

`history_id` на `Field` додаје дугме `▐↓▌` које спушта редове раније укуцане у поља са тим id. OK бележи ред,
*Откажи* не бележи. Id-ови су обични стрингови, заједнички за све дијалоге:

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

Сталан списак уместо историје: поставите својство поља `choices` из Python-а
(`self.target.choices = ["/", "/tmp"]`).

## Дугмад

`buttons:` бира ред дугмади који дијалог приказује:

| `buttons` | Ред | Одговори |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (подразумевано) | OK, *Откажи* | `accept()`, `None` |
| `"ok-cancel-help"` | OK, *Откажи*, *Помоћ* | као изнад |
| `"yes-no"` | *Да*, *Не* | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | *Да*, *Не*, *Откажи* | `True`, `False`, `None` |
| `"none"` | ништа | шта год кажу сопствена дугмад дијалога |

Друга дугмад: напишите `buttons: "none"`, ставите своја дугмад у
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) и наведите их у `buttons_row`,
да би у редоследу Tab-а дошла последња.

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

- `default: True` је дугме које Enter притиска ма где био фокус.
- `command:` чини да дугме тражи наредбу, као што би то учинио њен тастер, уместо да емитује клик.
- `prompt` је порука изнад дугмади; приказује се само док није празна.

## Покретање дијалога

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) приказује дијалог и враћа
његов одговор када се затвори. **Руковалац (handler) га покреће и враћа се; никада га не чека (await)**, јер руковалац
држи петљу која би исцртала дијалог. `execute()` баца изузетак ако то покушате.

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

Оквиру са поруком није потребан сопствени документ:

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

## Дијалог изграђен у Python-у, покренут без екрана

Исто ради и потпуно без означавања. Деца дијалога задржавају геометрију која им је дата:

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

## Провера уноса

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) се пита пре него што OK затвори
дијалог. Вратите False да бисте га задржали отвореним са оним што је корисник укуцао; разлог реците сами.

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

Питање пре одбацивања (Esc, иконица за затварање, клик изван) су
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) и
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), исти пар који има и
прозор (видите [Прозори и менији](10-windows-and-menus.md#питање-пре-затварања)).

Из Python-а [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) затвара дијалог са
тим одговором.

## Четири правила

- **Руковалац покреће дијалог; он га не чека.** `self.spawn(self.work())`, па затим `await dialog.execute()` унутар
  `work`.
- **Геометрија дијалога је везана.** Постављајте `modal_width`/`modal_height`, никада `width`/`height`: дословна
  величина се при приказу дијалога преписује на цео екран, а додела преко везивања основне класе баца изузетак.
- **Контроле изведеног дијалога долазе у стаблу после дугмади његове основне класе.** `Dialog` премешта своју
  сопствену дугмад на крај редоследа Tab-а; дијалог са сопственом дугмади наводи их у `buttons_row`.
- **Ефекти иду у `mounted()`, не у `__init__`**, јер се дијалог уклања када се затвори, а то их уништава.

## Распореди

Распоред (layout) поставља своју децу; она не узимају `x`/`y`/`anchors`. Свако дете тражи простор наговештајима
стила: `basis` (ћелије), `grow` (удео у ономе што преостане, подразумевано 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` и `StackLayout` налазе се у
`navml/widgets/layout/`.
