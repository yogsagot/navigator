<!-- source: 6b5688c2e2ed -->
# Дыялогі і элементы кіравання

Дыялог — гэта [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): мадальнае акно ў рамцы,
выраўнаванае па цэнтры, з радом кнопак і адказам. На гэтай старонцы мы будуем дыялог, запускаем яго і чытаем, што ён
адказвае.

## Дыялог у разметцы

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

- `modal_width`/`modal_height` задаюць памер акна; базавы клас выраўноўвае яго па цэнтры.
- Без радка `buttons:` дыялог паказвае ўнізе кнопкі *ОК* і *Скасаваць*.
- Tab праходзіць па элементах кіравання ў парадку дрэва, уласныя кнопкі дыялога — апошнімі. Alt+літара пераходзіць
  да элемента кіравання, у подпісе якога гэтая літара пазначана `~`.

## Элементы кіравання

| Элемент кіравання | Што ён утрымлівае |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, з пераносам пры `wrap: True`; ніколі не атрымлівае фокус |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | подпіс, чыя літара `~X~` перадае фокус яго `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | адзін радок тэксту, `value`; `password: True` паказвае `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` і неабавязковая кнопка гісторыі ў адзін рад; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` — набор бітаў, біт *i* для пункта *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` — індэкс выбранага |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; адпраўляе `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` і `cursor` |

Аднарадковыя элементы кіравання (`Label`, `InputLine`, `Field`, `StaticText`) па змаўчанні маюць вышыню ў адзін
радок; не пішыце пад імі `height: 1`.

### Гісторыя

`history_id` у `Field` дадае кнопку `▐↓▌`, якая разгортвае радкі, раней уведзеныя ў палі з такім самым id. *ОК*
запісвае радок, *Скасаваць* — не. Id — гэта звычайныя радкі, агульныя для ўсіх дыялогаў:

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

Фіксаваны спіс замест гісторыі: задайце полю `choices` з Python (`self.target.choices = ["/", "/tmp"]`).

## Кнопкі

`buttons:` выбірае рад кнопак, які паказвае дыялог:

| `buttons` | Рад | Адказы |
|---|---|---|
| `"ok"` | ОК | `accept()` |
| `"ok-cancel"` (па змаўчанні) | ОК, Скасаваць | `accept()`, `None` |
| `"ok-cancel-help"` | ОК, Скасаваць, Дапамога | як вышэй |
| `"yes-no"` | Так, Не | `True`, `False`; Esc — `None` |
| `"yes-no-cancel"` | Так, Не, Скасаваць | `True`, `False`, `None` |
| `"none"` | нічога | тое, што адказваюць уласныя кнопкі дыялога |

Іншыя кнопкі: напішыце `buttons: "none"`, змясціце свае кнопкі ў
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) і пералічыце іх у `buttons_row`,
каб яны ішлі апошнімі ў парадку абыходу па Tab.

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

- `default: True` — кнопка, якую націскае Enter, дзе б ні быў фокус.
- `command:` прымушае кнопку запытваць каманду, як гэта зрабіла б яе клавіша, замест таго каб адпраўляць націсканне.
- `prompt` — паведамленне над кнопкамі; яно паказваецца, толькі пакуль не пустое.

## Запуск дыялога

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) паказвае дыялог і вяртае
яго адказ, калі ён закрываецца. **Апрацоўшчык запускае дыялог і вяртаецца; ён ніколі не чакае яго праз `await`**,
бо апрацоўшчык трымае цыкл, які маляваў бы дыялог. `execute()` выклікае выключэнне, калі паспрабаваць.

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

Акну паведамлення не патрэбны ўласны дакумент:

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

## Дыялог, пабудаваны ў Python і запушчаны без экрана

Тое самае працуе зусім без разметкі. Даччыныя элементы дыялога захоўваюць зададзеную ім геаметрыю:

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

## Праверка ўводу

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) пытаецца перад тым, як *ОК* закрые
дыялог. Вярніце False, каб пакінуць яго адкрытым з тым, што ўвёў карыстальнік; растлумачце прычыну самі.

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

Пытанне перад адмовай (Esc, значок закрыцця, пстрычка па-за акном) — гэта
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) і
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), тая самая пара, што і ў
акна (гл. [Вокны і меню](10-windows-and-menus.md#пытанне-перад-закрыццём)).

З Python [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) закрывае дыялог з
гэтым адказам.

## Чатыры правілы

- **Апрацоўшчык запускае дыялог; ён не чакае яго.** `self.spawn(self.work())`, а потым `await dialog.execute()`
  унутры `work`.
- **Геаметрыя дыялога прывязаная.** Задавайце `modal_width`/`modal_height`, ніколі не `width`/`height`: літаральны
  памер перазапісваецца на ўвесь экран, калі дыялог паказваецца, а прысвойванне па-над прывязкай базавага класа
  выклікае выключэнне.
- **Элементы кіравання вытворнага дыялога ідуць у дрэве пасля кнопак яго базавага класа.** `Dialog` пераносіць свае
  кнопкі ў канец парадку абыходу па Tab; дыялог з уласнымі кнопкамі пералічвае іх у `buttons_row`.
- **Эфекты месцяцца ў `mounted()`, а не ў `__init__`**, бо дыялог выдаляецца пры закрыцці, і гэта ліквідуе іх.

## Кампаноўкі

Кампаноўка размяшчае свае даччыныя элементы; яны не атрымліваюць `x`/`y`/`anchors`. Кожны даччыны элемент просіць
месца праз падказкі стылю: `basis` (у клетках), `grow` (доля астатняга месца, па змаўчанні 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` і `StackLayout` знаходзяцца ў `navml/widgets/layout/`.
