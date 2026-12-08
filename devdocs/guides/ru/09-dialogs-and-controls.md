<!-- source: 6b5688c2e2ed -->
# Диалоги и элементы управления

Диалог — это [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): модальное окно в рамке, по
центру экрана, с рядом кнопок и ответом. На этой странице диалог строится, запускается, и читается его ответ.

## Диалог в разметке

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

- `modal_width`/`modal_height` задают размер окна; базовый класс центрирует его.
- Без строки `buttons:` диалог показывает внизу кнопки OK и Отмена.
- Tab проходит по элементам управления в порядке дерева, собственные кнопки диалога — последними. Alt+буква
  переходит к элементу управления, в подписи которого эта буква отмечена `~`.

## Элементы управления

| Элемент управления | Что он содержит |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, с переносом по словам при `wrap: True`; никогда не получает фокус |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | подпись, буква `~X~` которой передаёт фокус её `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | одна строка текста, `value`; `password: True` показывает `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` и необязательная кнопка истории в один ряд; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` — набор битов, бит *i* для пункта *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` — индекс выбранного пункта |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; отправляет `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` и `cursor` |

Однострочные элементы управления (`Label`, `InputLine`, `Field`, `StaticText`) по умолчанию имеют высоту в одну
строку; не пишите под ними `height: 1`.

### История

`history_id` у `Field` добавляет кнопку `▐↓▌`, которая раскрывает строки, введённые раньше в поля с этим id. OK
запоминает строку, Отмена — нет. Id — обычные строки, общие для всех диалогов:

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

Фиксированный список вместо истории: задайте `choices` поля из Python (`self.target.choices = ["/", "/tmp"]`).

## Кнопки

`buttons:` выбирает ряд кнопок, который показывает диалог:

| `buttons` | Ряд | Ответы |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (по умолчанию) | OK, Отмена | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Отмена, Помощь | как выше |
| `"yes-no"` | Да, Нет | `True`, `False`; Esc — `None` |
| `"yes-no-cancel"` | Да, Нет, Отмена | `True`, `False`, `None` |
| `"none"` | ничего | то, что отвечают собственные кнопки диалога |

Другие кнопки: напишите `buttons: "none"`, поместите свои кнопки в
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) и перечислите их в `buttons_row`,
чтобы они шли последними в порядке обхода по Tab.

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

- `default: True` — кнопка, которую нажимает Enter, где бы ни был фокус.
- `command:` заставляет кнопку запрашивать команду, как это сделала бы её клавиша, вместо того чтобы отправлять щелчок.
- `prompt` — сообщение над кнопками; оно показывается, только пока не пусто.

## Запуск диалога

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) показывает диалог и
возвращает его ответ, когда он закрывается. **Обработчик запускает его и возвращает управление; он никогда не ждёт
его через await**, потому что обработчик занимает цикл, который должен отрисовать диалог. Если попытаться,
`execute()` выбросит исключение.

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

Окну сообщения не нужен собственный документ:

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

## Диалог, построенный в Python, запущенный без экрана

То же самое работает совсем без разметки. Дочерние элементы диалога сохраняют заданную им геометрию:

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

## Проверка ввода

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) вызывается перед тем, как OK закроет
диалог. Верните False, чтобы оставить его открытым с тем, что ввёл пользователь; причину сообщите сами.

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

Вопрос перед закрытием (Esc, значок закрытия, щелчок вне окна) — это
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) и
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), та же пара, что и у окна
(см. [Окна и меню](10-windows-and-menus.md#вопрос-перед-закрытием)).

Из Python [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) закрывает диалог с этим
ответом.

## Четыре правила

- **Обработчик запускает диалог, а не ждёт его.** `self.spawn(self.work())`, затем `await dialog.execute()` внутри
  `work`.
- **Геометрия диалога привязана.** Задавайте `modal_width`/`modal_height`, никогда `width`/`height`: литеральный
  размер при показе диалога перезаписывается на весь экран, а присваивание поверх привязки базового класса
  выбрасывает исключение.
- **Элементы управления производного диалога идут в дереве после кнопок базового класса.** `Dialog` переносит свои
  кнопки в конец порядка обхода; диалог с собственными кнопками перечисляет их в `buttons_row`.
- **Эффекты размещаются в `mounted()`, а не в `__init__`**, поскольку при закрытии диалог удаляется, и это их
  уничтожает.

## Компоновки

Компоновка сама размещает свои дочерние элементы; у них нет `x`/`y`/`anchors`. Каждый дочерний элемент запрашивает
место подсказками стиля: `basis` (в ячейках), `grow` (доля оставшегося места, по умолчанию 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` и `StackLayout` находятся в `navml/widgets/layout/`.
