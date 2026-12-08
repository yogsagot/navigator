<!-- source: 6b5688c2e2ed -->
# Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ

Равзанаи гуфтугӯ ин [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) аст: қуттии модалии
чаҳорчӯбадор дар маркази экран, бо қатори тугмаҳо ва ҷавоб. Дар ин саҳифа як равзанаи гуфтугӯ сохта, иҷро карда
мешавад ва ҷавоби он хонда мешавад.

## Равзанаи гуфтугӯ дар нишонагузорӣ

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

- `modal_width`/`modal_height` андозаи қуттиро муайян мекунанд; синфи асосӣ онро дар марказ мегузорад.
- Агар сатри `buttons:` набошад, равзанаи гуфтугӯ дар поён тугмаҳои OK ва *Бекор*-ро нишон медиҳад.
- Tab аз рӯи тартиби дарахт аз унсурҳои идоракунӣ мегузарад, тугмаҳои худи равзанаи гуфтугӯ дар охир. Alt+ҳарф ба
  унсури идоракунӣ мебарад, ки дар сарлавҳаи он ҳамон ҳарф бо `~` ишора шудааст.

## Унсурҳои идоракунӣ

| Унсури идоракунӣ | Чӣ нигоҳ медорад |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, бо `wrap: True` ба сатрҳо тақсим мешавад; ҳеҷ гоҳ фокус намегирад |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | сарлавҳае, ки ҳарфи `~X~`-и он фокусро ба `link`-и худ медиҳад |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | як сатри матн, `value`; `password: True` ба ҷои ҳарфҳо `*` нишон медиҳад |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` ва тугмаи ихтиёрии таърих дар як қатор; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` маҷмӯи битҳост, бити *i* барои банди *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` индекси интихобшуда аст |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` мефиристад |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` ва `cursor` |

Унсурҳои якқатора (`Label`, `InputLine`, `Field`, `StaticText`) бе ишора баландии як қатор доранд; дар зери онҳо
`height: 1` нанависед.

### Таърих

`history_id` дар `Field` тугмаи `▐↓▌`-ро илова мекунад, ки сатрҳоеро, ки пештар дар майдонҳои ҳамин id ворид шуда
буданд, мекушояд. OK сатрро сабт мекунад; *Бекор* не. Id-ҳо сатрҳои оддӣ мебошанд ва дар байни равзанаҳои гуфтугӯ
муштараканд:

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

Барои рӯйхати собит ба ҷои таърих `choices`-и майдонро аз Python таъин кунед (`self.target.choices = ["/", "/tmp"]`).

## Тугмаҳо

`buttons:` қатореро интихоб мекунад, ки равзанаи гуфтугӯ нишон медиҳад:

| `buttons` | Қатор | Ҷавобҳо |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (бе ишора) | OK, Бекор | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Бекор, Ёрӣ | мисли боло |
| `"yes-no"` | Ҳа, Не | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Ҳа, Не, Бекор | `True`, `False`, `None` |
| `"none"` | ҳеҷ чиз | он чи тугмаҳои худи равзанаи гуфтугӯ мегӯянд |

Тугмаҳои дигар: `buttons: "none"` нависед, тугмаҳои худро дар
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) гузоред ва онҳоро дар
`buttons_row` номбар кунед, то дар тартиби Tab охирин бошанд.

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

- `default: True` тугмаест, ки Enter онро пахш мекунад, фокус дар куҷое ки бошад.
- `command:` тугмаро водор мекунад, ки ба ҷои фиристодани клик, мисли тугмаи клавиатураи худ фармон дархост кунад.
- `prompt` паёми болои тугмаҳост; он танҳо то даме ки холӣ нест, нишон дода мешавад.

## Иҷро кардани равзанаи гуфтугӯ

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) равзанаи гуфтугӯро нишон
медиҳад ва ҳангоми пӯшида шуданаш ҷавоби онро бармегардонад. **Коркардкунанда онро оғоз мекунад ва бармегардад; ҳеҷ
гоҳ интизори он намешавад (await)**, зеро коркардкунанда даври ҳодисаҳоеро банд медорад, ки бояд равзанаи гуфтугӯро
кашад. Агар кӯшиш кунед, `execute()` истисно мебарорад.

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

Қуттии паём ҳуҷҷати алоҳида талаб намекунад:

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

## Равзанаи гуфтугӯе, ки дар Python сохта шуда, бе экран (headless) иҷро мешавад

Ҳамин кор бе ягон нишонагузорӣ ҳам мешавад. Фарзандони равзанаи гуфтугӯ геометрияеро, ки ба онҳо дода шудааст,
нигоҳ медоранд:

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

## Санҷиши дурустӣ

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) пеш аз он ки OK равзанаи гуфтугӯро
пӯшад, пурсида мешавад. False баргардонед, то он бо он чи корбар ворид кардааст, кушода монад; сабабашро худатон
гӯед.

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

Пурсидан пеш аз рад кардан (Esc, нишонаи пӯшидан, клик берун аз он) кори
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) ва
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) аст, ҳамон ҷуфте, ки
тиреза дорад (нигаред ба [Тирезаҳо ва менюҳо](10-windows-and-menus.md#пурсидан-пеш-аз-пӯшидан)).

Аз Python [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) равзанаи гуфтугӯро бо
ҳамон ҷавоб мепӯшад.

## Чор қоида

- **Коркардкунанда равзанаи гуфтугӯро оғоз мекунад; интизори он намешавад.** `self.spawn(self.work())`, сипас
  `await dialog.execute()` дар дохили `work`.
- **Геометрияи равзанаи гуфтугӯ пайваст аст.** `modal_width`/`modal_height`-ро таъин кунед, ҳеҷ гоҳ `width`/`height`-ро
  не: андозаи аниқ ҳангоми нишон додани равзанаи гуфтугӯ бо тамоми экран иваз мешавад ва таъин кардани қимат болои
  пайвастани синфи асосӣ истисно мебарорад.
- **Унсурҳои идоракунии равзанаи гуфтугӯи ворисӣ дар дарахт пас аз тугмаҳои синфи асосӣ меоянд.** `Dialog` тугмаҳои
  худро ба охири тартиби Tab мегузаронад; равзанаи гуфтугӯе, ки тугмаҳои худро дорад, онҳоро дар `buttons_row` номбар
  мекунад.
- **Эффектҳо дар `mounted()` ҷой доранд, на дар `__init__`**, зеро равзанаи гуфтугӯ ҳангоми пӯшиданаш хориҷ карда
  мешавад ва ин онҳоро бекор мекунад.

## Ҷойгиркуниҳо

Ҷойгиркунӣ фарзандони худро ҷой медиҳад; онҳо `x`/`y`/`anchors` намегиранд. Ҳар фарзанд бо ишораҳои услуб ҷой
мепурсад: `basis` (ҳуҷайраҳо), `grow` (ҳиссаи боқимонда, бе ишора 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` ва `StackLayout` дар `navml/widgets/layout/` ҷой
доранд.
