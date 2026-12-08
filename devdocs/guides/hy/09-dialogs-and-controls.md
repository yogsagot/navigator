<!-- source: 6b5688c2e2ed -->
# Երկխոսության պատուհաններ և կառավարման տարրեր

Երկխոսության պատուհանը [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) է՝ շրջանակով, կենտրոնում տեղադրված մոդալ պատուհան՝ կոճակների շարքով և պատասխանով։ Այս էջում կառուցում ենք այդպիսի պատուհան, գործարկում այն և կարդում նրա պատասխանը։

## Երկխոսության պատուհան նշագրման մեջ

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

- `modal_width`/`modal_height` հատկությունները տալիս են պատուհանի չափը, իսկ բազային դասը այն կենտրոնացնում է։
- Եթե `buttons:` տող չկա, երկխոսության պատուհանը ներքևում ցույց է տալիս OK և *Չեղարկել* կոճակները։
- Tab-ը անցնում է կառավարման տարրերով ծառի հերթականությամբ, իսկ երկխոսության պատուհանի սեփական կոճակները՝ վերջում։ Alt+տառը տանում է այն կառավարման տարրին, որի վերնագրում այդ տառը նշված է `~`-ով։

## Կառավարման տարրեր

| Կառավարման տարր | Ինչ է պահում |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, որը տողադարձվում է `wrap: True`-ի դեպքում. երբեք ֆոկուս չի ստանում |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | վերնագիր, որի `~X~` տառը ֆոկուսը տալիս է իր `link` տարրին |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | տեքստի մեկ տող՝ `value`. `password: True` արժեքով ցույց է տալիս `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | մեկ շարքում `Label`, `InputLine` և ոչ պարտադիր պատմության կոճակ. `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`. `value`-ն բիթերի բազմություն է, *i* բիթը՝ *i* տարրի համար |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`. `value`-ն ընտրված տարրի ինդեքսն է |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`. արձակում է `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` և `cursor` |

Մեկ տողանի կառավարման տարրերը (`Label`, `InputLine`, `Field`, `StaticText`) լռելյայն մեկ տող բարձրություն ունեն. դրանց տակ `height: 1` մի գրեք։

### Պատմություն

`Field` տարրի `history_id` հատկությունը ավելացնում է `▐↓▌` կոճակ, որը բացում է նույն id-ով դաշտերում նախկինում մուտքագրված տողերը։ OK-ն տողը գրանցում է, *Չեղարկել*-ը՝ ոչ։ Id-ները սովորական տողեր են, որոնք ընդհանուր են երկխոսության պատուհանների միջև․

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

Պատմության փոխարեն ֆիքսված ցուցակի համար դաշտի `choices` հատկությունը սահմանեք Python-ից (`self.target.choices = ["/", "/tmp"]`)։

## Կոճակներ

`buttons:` հատկությունը ընտրում է, թե կոճակների որ շարքը ցույց տա երկխոսության պատուհանը․

| `buttons` | Շարք | Պատասխաններ |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (լռելյայն) | OK, Չեղարկել | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Չեղարկել, Ուղեցույց | ինչպես վերևում |
| `"yes-no"` | Այո, Ոչ | `True`, `False`. Esc՝ `None` |
| `"yes-no-cancel"` | Այո, Ոչ, Չեղարկել | `True`, `False`, `None` |
| `"none"` | ոչինչ | այն, ինչ ասում են երկխոսության պատուհանի սեփական կոճակները |

Այլ կոճակների համար գրեք `buttons: "none"`, ձեր կոճակները դրեք [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)-ի մեջ և թվարկեք դրանք `buttons_row`-ում, որպեսզի Tab-ի հերթականությամբ դրանք լինեն վերջինը։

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

- `default: True` կոճակն այն է, որը սեղմում է Enter-ը, որտեղ էլ լինի ֆոկուսը։
- `command:` հատկությունը ստիպում է կոճակին սեղմման իրադարձություն արձակելու փոխարեն խնդրել հրամանը, ինչպես կաներ նրա ստեղնը։
- `prompt`-ը կոճակների վերևի հաղորդագրությունն է. այն ցուցադրվում է միայն այնքան ժամանակ, քանի դեռ դատարկ չէ։

## Երկխոսության պատուհանի գործարկում

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) մեթոդը ցույց է տալիս երկխոսության պատուհանը և վերադարձնում նրա պատասխանը, երբ այն փակվում է։ **Մշակիչը այն գործարկում է և վերադառնում. այն երբեք չի սպասում (await) դրան**, որովհետև մշակիչը զբաղեցնում է այն ցիկլը, որը պետք է նկարեր երկխոսության պատուհանը։ Եթե փորձեք, `execute()`-ը բացառություն է նետում։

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

Հաղորդագրության պատուհանին սեփական փաստաթուղթ պետք չէ․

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

## Python-ով կառուցված երկխոսության պատուհան՝ առանց էկրանի

Նույնը աշխատում է առանց որևէ նշագրման։ Երկխոսության պատուհանի զավակները պահպանում են իրենց տրված երկրաչափությունը․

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

## Ստուգում

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) մեթոդը հարցվում է, նախքան OK-ն կփակի երկխոսության պատուհանը։ Վերադարձրեք False, որպեսզի այն մնա բաց՝ օգտատիրոջ մուտքագրածով. պատճառն ինքներդ ասեք։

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

Փակելուց առաջ հարցնելը (Esc, փակման պատկերակ, սեղմում դրսում) [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) և [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) մեթոդների գործն է. նույն զույգն ունի նաև պատուհանը (տե՛ս [Պատուհաններ և մենյուներ](10-windows-and-menus.md#հարցնել-փակելուց-առաջ))։

Python-ից [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) մեթոդը փակում է երկխոսության պատուհանը այդ պատասխանով։

## Չորս կանոն

- **Մշակիչը գործարկում է երկխոսության պատուհանը, բայց չի սպասում դրան։** `self.spawn(self.work())`, իսկ հետո `await dialog.execute()`՝ `work`-ի ներսում։
- **Երկխոսության պատուհանի երկրաչափությունը կապված է։** Սահմանեք `modal_width`/`modal_height`, երբեք՝ `width`/`height`. բառացի չափը պատուհանը ցուցադրելիս վերագրվում է ամբողջ էկրանի չափով, իսկ բազային դասի կապման վրա վերագրելը բացառություն է նետում։
- **Ժառանգված երկխոսության պատուհանի կառավարման տարրերը ծառում գալիս են բազային դասի կոճակներից հետո։** `Dialog`-ը իր կոճակները տեղափոխում է Tab-ի հերթականության վերջ. սեփական կոճակներով երկխոսության պատուհանը դրանք թվարկում է `buttons_row`-ում։
- **Էֆեկտները դրվում են `mounted()`-ում, ոչ թե `__init__`-ում**, քանի որ երկխոսության պատուհանը փակվելիս հեռացվում է, և դա ոչնչացնում է դրանք։

## Դասավորություններ

Դասավորությունը տեղադրում է իր զավակներին. դրանք չեն ստանում `x`/`y`/`anchors`։ Յուրաքանչյուր զավակ տեղ է խնդրում ոճի հուշումներով՝ `basis` (բջիջներ) և `grow` (մնացածից բաժին, լռելյայն 1)։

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` և `StackLayout` դասավորությունները գտնվում են `navml/widgets/layout/`-ում։
