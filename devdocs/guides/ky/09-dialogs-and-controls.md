<!-- source: 6b5688c2e2ed -->
# Диалогдор жана башкаруу элементтери

Диалог — бул [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): рамкадагы, экрандын ортосундагы
модалдык терезе, анын баскычтар катары жана жообу бар. Бул баракта диалог түзүлөт, иштетилет жана анын жообу окулат.

## Белгилөөдөгү диалог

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

- `modal_width`/`modal_height` терезенин өлчөмүн берет; негизги класс аны ортого жайгаштырат.
- `buttons:` сабы жок болсо, диалог төмөн жагында OK жана Токтотуу баскычтарын көрсөтөт.
- Tab башкаруу элементтерин дарактагы тартибинде аралап өтөт, диалогдун өз баскычтары эң акырында. Alt+тамга аталышында
  ошол тамга `~` менен белгиленген башкаруу элементине өтөт.

## Башкаруу элементтери

| Башкаруу элементи | Эмнени кармайт |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` менен саптарга бөлүнөт; эч качан фокус албайт |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | аталыш, анын `~X~` тамгасы `link` элементине фокус берет |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | бир сап текст, `value`; `password: True` болсо `*` көрсөтөт |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | бир катардагы `Label`, `InputLine` жана милдеттүү эмес тарых баскычы; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` — биттер жыйындысы, *i* пункту үчүн *i* бити |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` — тандалган пункттун индекси |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` окуясын чыгарат |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` жана `cursor` |

Бир саптуу башкаруу элементтеринин (`Label`, `InputLine`, `Field`, `StaticText`) бийиктиги демейки боюнча бир сап;
алардын астына `height: 1` деп жазбаңыз.

### Тарых

`Field` элементиндеги `history_id` `▐↓▌` баскычын кошот, ал ушул id менен талааларга мурда терилген саптардын
тизмесин ачат. OK сапты тарыхка жазат; Токтотуу жазбайт. Id'лер — диалогдор ортосунда бөлүшүлгөн жөнөкөй саптар:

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

Тарыхтын ордуна туруктуу тизме керек болсо, талаанын `choices` касиетин Python'дон коюңуз
(`self.target.choices = ["/", "/tmp"]`).

## Баскычтар

`buttons:` диалог көрсөтө турган баскычтар катарын тандайт:

| `buttons` | Катар | Жооптор |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (демейки) | OK, Токтотуу | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Токтотуу, Жардам | жогорудагыдай |
| `"yes-no"` | Ооба, Жок | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Ооба, Жок, Токтотуу | `True`, `False`, `None` |
| `"none"` | эч нерсе | диалогдун өз баскычтары эмнени жооп берсе, ошол |

Башка баскычтар керек болсо: `buttons: "none"` деп жазыңыз, өз баскычтарыңызды
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) ичине коюңуз жана аларды
`buttons_row` тизмесине кошуңуз, ошондо алар Tab тартибинде акыркы болот.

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

- `default: True` — фокус кайда болбосун, Enter басуучу баскыч.
- `command:` баскычты чыкылдатуу окуясын чыгаруунун ордуна буйрукту сураган кылат, ал буйрукка байланган баскыч
  сыяктуу.
- `prompt` — баскычтардын үстүндөгү билдирүү; ал бош эмес кезде гана көрүнөт.

## Диалогду иштетүү

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) диалогду көрсөтөт жана ал
жабылганда анын жообун кайтарат. **Иштеткич аны баштайт да, кайтат; аны эч качан күтпөйт (await)**, анткени
иштеткич диалогду тарта турган циклди кармап турат. Аны күтүүгө аракет кылсаңыз, `execute()` өзгөчө кырдаал чыгарат.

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

Билдирүү терезесине өзүнчө белгилөө документи керек эмес:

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

## Python'до түзүлгөн, экрансыз иштетилген диалог

Ушул эле нерсе белгилөөсүз деле иштейт. Диалогдун балдар виджеттери аларга берилген геометрияны сакташат:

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

## Текшерүү

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) OK диалогду жабаардан мурун чакырылат.
Диалогду колдонуучу тергени менен ачык калтыруу үчүн False кайтарыңыз; себебин өзүңүз айтыңыз.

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

Жабуудан мурун суроо (Esc, жабуу белгиси, терезенин сыртын чыкылдатуу) —
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) жана
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), терезеде болгон ошол эле
жуп (караңыз: [Терезелер жана менюлар](10-windows-and-menus.md#жабуудан-мурун-суроо)).

Python'дон [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) диалогду ошол жооп
менен жабат.

## Төрт эреже

- **Иштеткич диалогду баштайт; аны күтпөйт.** `self.spawn(self.work())`, андан кийин `work` ичинде
  `await dialog.execute()`.
- **Диалогдун геометриясы байланыштырылган.** `width`/`height` эмес, `modal_width`/`modal_height` коюңуз: түз
  жазылган өлчөм диалог көрсөтүлгөндө толук экранга алмаштырылат, ал эми негизги класстын байланышынын үстүнөн маани
  ыйгаруу өзгөчө кырдаал чыгарат.
- **Туунду диалогдун башкаруу элементтери даракта негизги класстын баскычтарынан кийин келет.** `Dialog` өз
  баскычтарын Tab тартибинин аягына жылдырат; өз баскычтары бар диалог аларды `buttons_row` тизмесинде атайт.
- **Эффекттер `__init__` ичинде эмес, `mounted()` ичинде болот**, анткени диалог жабылганда алынып салынат, бул болсо
  аларды жок кылат.

## Жайгаштыруулар

Жайгаштыруу өз балдарын өзү жайгаштырат; аларга `x`/`y`/`anchors` берилбейт. Ар бир бала виджет стиль кеңештери
менен орун сурайт: `basis` (уячалар), `grow` (калган орундан үлүш, демейки боюнча 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` жана `StackLayout` `navml/widgets/layout/` ичинде
жайгашкан.
