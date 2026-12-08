<!-- source: 6b5688c2e2ed -->
# Діалоги та елементи керування

Діалог — це [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): модальне вікно в рамці, розміщене посередині екрана, з рядом кнопок і відповіддю. На цій сторінці діалог будується, запускається, і читається його відповідь.

## Діалог у розмітці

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

- `modal_width`/`modal_height` задають розмір вікна; базовий клас розміщує його посередині.
- Без рядка `buttons:` діалог показує внизу кнопки OK і «Скасувати».
- Tab обходить елементи керування в порядку дерева, власні кнопки діалогу — останніми. Alt+літера переводить фокус на елемент керування, у підписі якого ця літера позначена `~`.

## Елементи керування

| Елемент керування | Що він містить |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, з перенесенням рядків при `wrap: True`; ніколи не отримує фокус |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | підпис, чия літера `~X~` передає фокус його `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | один рядок тексту, `value`; `password: True` показує `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` і необов'язкова кнопка історії в один ряд; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` — набір бітів, біт *i* для пункту *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` — індекс вибраного пункту |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; надсилає `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` і `cursor` |

Однорядкові елементи керування (`Label`, `InputLine`, `Field`, `StaticText`) типово мають висоту в один рядок; не пишіть під ними `height: 1`.

### Історія

`history_id` у `Field` додає кнопку `▐↓▌`, яка розгортає рядки, раніше введені в поля з цим id. OK записує рядок до історії, «Скасувати» — ні. Id — звичайні рядки, спільні для всіх діалогів:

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

Фіксований список замість історії: задайте `choices` поля з Python (`self.target.choices = ["/", "/tmp"]`).

## Кнопки

`buttons:` вибирає ряд кнопок, який показує діалог:

| `buttons` | Ряд | Відповіді |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (типово) | OK, Скасувати | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Скасувати, Довідка | як вище |
| `"yes-no"` | Так, Ні | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Так, Ні, Скасувати | `True`, `False`, `None` |
| `"none"` | нічого | те, що відповідають власні кнопки діалогу |

Інші кнопки: напишіть `buttons: "none"`, розмістіть власні кнопки в [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) і перелічіть їх у `buttons_row`, щоб вони йшли останніми в порядку обходу Tab.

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

- `default: True` — кнопка, яку натискає Enter, хоч би де був фокус.
- `command:` змушує кнопку запитувати команду, як це зробила б її клавіша, замість надсилати клік.
- `prompt` — повідомлення над кнопками; воно показується, лише поки не порожнє.

## Запуск діалогу

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) показує діалог і повертає його відповідь, коли він закривається. **Обробник запускає діалог і повертає керування; він ніколи не чекає на нього (`await`)**, бо обробник утримує цикл, який мав би намалювати діалог. `execute()` викидає виняток, якщо ви спробуєте.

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

Вікну повідомлення не потрібен власний документ:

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

## Діалог, побудований у Python, запущений без екрана

Те саме працює й зовсім без розмітки. Дочірні елементи діалогу зберігають задану їм геометрію:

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

## Перевірка введення

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) викликається перед тим, як OK закриє діалог. Поверніть False, щоб діалог лишився відкритим із тим, що ввів користувач; поясніть причину самі.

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

Запит перед закриттям без відповіді (Esc, значок закриття, клік поза діалогом) — це [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) і [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), та сама пара, що й у вікна (див. [Вікна та меню](10-windows-and-menus.md#запит-перед-закриттям)).

З Python [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) закриває діалог із цією відповіддю.

## Чотири правила

- **Обробник запускає діалог; він на нього не чекає.** `self.spawn(self.work())`, а потім `await dialog.execute()` усередині `work`.
- **Геометрія діалогу прив'язана.** Задавайте `modal_width`/`modal_height`, ніколи `width`/`height`: буквальний розмір перезаписується на весь екран, коли діалог показується, а присвоєння поверх прив'язки базового класу викидає виняток.
- **Елементи керування похідного діалогу йдуть у дереві після кнопок його базового класу.** `Dialog` переносить власні кнопки в кінець порядку обходу Tab; діалог із власними кнопками перелічує їх у `buttons_row`.
- **Ефекти належать до `mounted()`, а не до `__init__`**, бо діалог видаляється, коли закривається, і це знищує його ефекти.

## Компонування

Компонування розміщує свої дочірні елементи; вони не мають `x`/`y`/`anchors`. Кожен дочірній елемент просить місце підказками стилю: `basis` (у клітинках), `grow` (частка залишку, типово 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` і `StackLayout` розташовані в `navml/widgets/layout/`.
