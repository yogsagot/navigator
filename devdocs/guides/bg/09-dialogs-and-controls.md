<!-- source: 6b5688c2e2ed -->
# Диалогови прозорци и контроли

Диалоговият прозорец е [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): модален прозорец с
рамка, центриран на екрана, с ред бутони и отговор. Тази страница изгражда един такъв прозорец, изпълнява го и чете
отговора му.

## Диалогов прозорец в маркирането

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

- `modal_width`/`modal_height` задават размера на прозореца; базовият клас го центрира.
- Без ред `buttons:` диалоговият прозорец показва OK и *Отказ* в долната си част.
- Tab минава през контролите в реда на дървото, като собствените бутони на диалога са последни. Alt+буква отива на
  контролата, чийто надпис отбелязва тази буква с `~`.

## Контроли

| Контрола | Какво съдържа |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, пренасян на редове с `wrap: True`; никога не получава фокус |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | надпис, чиято буква `~X~` дава фокус на неговия `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | един ред текст, `value`; `password: True` показва `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` и незадължителен бутон за история в един ред; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` е набор от битове, бит *i* за елемент *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` е индексът на избрания |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; изпраща `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` и `cursor` |

Едноредовите контроли (`Label`, `InputLine`, `Field`, `StaticText`) по подразбиране са високи един ред; не пишете
`height: 1` под тях.

### История

`history_id` на `Field` добавя бутон `▐↓▌`, който разгъва редовете, въвеждани по-рано в полета с този идентификатор. OK
записва реда, *Отказ* не го записва. Идентификаторите са обикновени низове, общи за всички диалогови прозорци:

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

Фиксиран списък вместо история: задайте `choices` на полето от Python (`self.target.choices = ["/", "/tmp"]`).

## Бутони

`buttons:` избира реда, който диалоговият прозорец показва:

| `buttons` | Ред | Отговори |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (по подразбиране) | OK, Отказ | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Отказ, Помощ | както по-горе |
| `"yes-no"` | Да, Не | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Да, Не, Отказ | `True`, `False`, `None` |
| `"none"` | нищо | каквото кажат собствените бутони на диалога |

Други бутони: напишете `buttons: "none"`, сложете своите бутони в
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) и ги изброете в `buttons_row`,
за да са последни в реда на обхождане с Tab.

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

- `default: True` е бутонът, който Enter натиска, където и да е фокусът.
- `command:` кара бутона да поиска команда, както би направил клавишът ѝ, вместо да изпрати щракване.
- `prompt` е съобщението над бутоните; показва се само докато не е празно.

## Изпълнение на диалогов прозорец

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) показва диалоговия прозорец и
връща отговора му, когато той се затвори. **Обработчикът го стартира и се връща; никога не го изчаква с `await`**,
защото обработчикът държи цикъла, който трябва да изрисува диалога. Ако опитате, `execute()` хвърля изключение.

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

Прозорецът със съобщение не се нуждае от собствен документ:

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

## Диалогов прозорец, изграден в Python и изпълнен без екран

Същото работи и изобщо без маркиране. Децата на диалоговия прозорец запазват геометрията, която им е дадена:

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

## Проверка на въведеното

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) се извиква, преди OK да затвори
диалоговия прозорец. Върнете False, за да остане той отворен с въведеното от потребителя; обяснете причината сами.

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

Питането преди затваряне без потвърждение (Esc, иконата за затваряне, щракване извън прозореца) е
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) и
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), същата двойка, която има
и прозорецът (вижте [Прозорци и менюта](10-windows-and-menus.md#питане-преди-затваряне)).

От Python [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) затваря диалоговия
прозорец с този отговор.

## Четири правила

- **Обработчикът стартира диалоговия прозорец; той не го изчаква.** `self.spawn(self.work())`, а след това
  `await dialog.execute()` вътре в `work`.
- **Геометрията на диалоговия прозорец е обвързана.** Задавайте `modal_width`/`modal_height`, никога
  `width`/`height`: буквално зададен размер се презаписва с целия екран, когато диалогът се покаже, а присвояването
  върху обвързването на базовия клас хвърля изключение.
- **Контролите на производен диалогов прозорец идват след бутоните на базовия клас в дървото.** `Dialog` премества
  собствените си бутони в края на реда на обхождане; диалог със собствени бутони ги изброява в `buttons_row`.
- **Ефектите се създават в `mounted()`, а не в `__init__`**, защото диалоговият прозорец се премахва при затваряне, а
  това ги унищожава.

## Подредби

Подредбата (layout) разполага децата си; те не получават `x`/`y`/`anchors`. Всяко дете иска място чрез стилови
подсказки: `basis` (клетки), `grow` (дял от останалото, по подразбиране 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` и `StackLayout` се намират в `navml/widgets/layout/`.
