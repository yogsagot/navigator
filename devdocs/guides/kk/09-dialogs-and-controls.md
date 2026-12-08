<!-- source: 6b5688c2e2ed -->
# Диалог терезелері және басқару элементтері

Диалог терезесі -- бұл [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): жақтаумен
қоршалған, ортаға қойылған, батырмалар қатары бар және жауап қайтаратын модальды терезе. Бұл бетте біз оны құрамыз,
іске қосамыз және оның жауабын оқимыз.

## Белгілеудегі диалог терезесі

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

- `modal_width`/`modal_height` терезенің өлшемін береді; базалық класс оны ортаға қояды.
- `buttons:` жолы болмаса, диалог терезесі төменде OK және *Болдырмау* батырмаларын көрсетеді.
- Tab басқару элементтерін ағаштағы ретпен аралайды, диалогтың өз батырмалары -- ең соңында. Alt+әріп тақырыбында
  сол әріп `~` арқылы белгіленген басқару элементіне өтеді.

## Басқару элементтері

| Басқару элементі | Нені сақтайды |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` болса тасымалданады; ешқашан фокус алмайды |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | `~X~` әрпі өзінің `link` элементіне фокус беретін жазу |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | бір жол мәтін, `value`; `password: True` болса `*` көрсетеді |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | бір қатардағы `Label`, `InputLine` және қосымша тарих батырмасы; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` -- биттер жиыны, *i*-ші бит *i*-ші элементке сәйкес |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` -- таңдалған элементтің индексі |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` жібереді |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` және `cursor` |

Бір қатарлы басқару элементтерінің (`Label`, `InputLine`, `Field`, `StaticText`) биіктігі әдепкі бойынша бір қатар;
оларға `height: 1` жазбаңыз.

### Тарих

`Field` элементіндегі `history_id` `▐↓▌` батырмасын қосады, ол осы id-і бар өрістерге бұрын терілген жолдарды
ашылмалы тізіммен көрсетеді. OK жолды жазып қояды, *Болдырмау* -- жоқ. Id-лер -- диалог терезелері арасында ортақ
қарапайым жолдар:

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

Тарихтың орнына тұрақты тізім керек болса, өрістің `choices` қасиетін Python-нан орнатыңыз
(`self.target.choices = ["/", "/tmp"]`).

## Батырмалар

`buttons:` диалог терезесі көрсететін батырмалар қатарын таңдайды:

| `buttons` | Қатар | Жауаптар |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (әдепкі) | OK, Болдырмау | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Болдырмау, Анықтама | жоғарыдағыдай |
| `"yes-no"` | Иә, Жоқ | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Иә, Жоқ, Болдырмау | `True`, `False`, `None` |
| `"none"` | ештеңе | диалогтың өз батырмалары не айтса, сол |

Басқа батырмалар керек болса: `buttons: "none"` деп жазыңыз, өз батырмаларыңызды
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) ішіне қойып, оларды
`buttons_row` ішінде атаңыз -- сонда олар Tab ретінде ең соңында келеді.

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

- `default: True` -- фокус қайда болса да Enter басатын батырма.
- `command:` батырманы басу оқиғасын жіберудің орнына, өз пернесі сияқты, пәрменді сұратады.
- `prompt` -- батырмалардың үстіндегі хабар; ол бос болмаған кезде ғана көрсетіледі.

## Диалог терезесін іске қосу

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) диалог терезесін көрсетеді
және ол жабылғанда оның жауабын қайтарады. **Өңдеуіш оны іске қосып, қайтады; ешқашан оны await етпейді**, өйткені
өңдеуіш диалог терезесін сызатын циклді ұстап тұрады. Олай етуге тырыссаңыз, `execute()` ерекше жағдай лақтырады.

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

Хабар терезесіне өз құжаты қажет емес:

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

## Python-да құрылған диалог терезесі, экрансыз іске қосылған

Дәл осы белгілеусіз де жұмыс істейді. Диалог терезесінің ішкі элементтері өздеріне берілген геометрияны сақтайды:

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

## Тексеру

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) OK диалог терезесін жаппас бұрын
сұралады. Пайдаланушы терген мәтінмен терезені ашық қалдыру үшін False қайтарыңыз; себебін өзіңіз айтыңыз.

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

Терезені жабудан (Esc, жабу белгішесі, терезеден тыс шерту) бұрын сұрау --
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) және
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), терезеде де дәл осы
жұп бар ([Терезелер мен мәзірлер](10-windows-and-menus.md#жаппас-бұрын-сұрау) бетін қараңыз).

Python-нан [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) диалог терезесін
сол жауаппен жабады.

## Төрт ереже

- **Өңдеуіш диалог терезесін іске қосады; оны күтпейді.** `self.spawn(self.work())`, ал
  `await dialog.execute()` -- `work` ішінде.
- **Диалог терезесінің геометриясы байланған.** `width`/`height` емес, `modal_width`/`modal_height` орнатыңыз:
  тұрақты өлшем диалог көрсетілгенде толық экранға қайта жазылады, ал базалық класстың байлауының үстінен мән беру
  ерекше жағдай лақтырады.
- **Туынды диалог терезесінің басқару элементтері ағашта базалық класстың батырмаларынан кейін келеді.** `Dialog`
  өз батырмаларын Tab ретінің соңына жылжытады; өз батырмалары бар диалог терезесі оларды `buttons_row` ішінде
  атайды.
- **Эффектілер `__init__` ішінде емес, `mounted()` ішінде болады**, өйткені диалог терезесі жабылғанда алынып
  тасталады, ал бұл оларды жояды.

## Орналасулар

Орналасу (layout) өз ішкі элементтерін орналастырады; оларда `x`/`y`/`anchors` болмайды. Әр ішкі элемент стиль
нұсқаулары арқылы орын сұрайды: `basis` (ұяшықтар), `grow` (қалған орыннан үлес, әдепкі бойынша 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` және `StackLayout` `navml/widgets/layout/`
ішінде орналасқан.
