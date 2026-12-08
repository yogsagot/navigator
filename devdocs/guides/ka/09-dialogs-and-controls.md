<!-- source: 6b5688c2e2ed -->
# დიალოგები და მართვის ელემენტები

დიალოგი არის [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): ჩარჩოში ჩასმული, ცენტრში
მოთავსებული მოდალური ფანჯარა ღილაკების რიგით და პასუხით. ამ გვერდზე ერთ დიალოგს ავაგებთ, გავუშვებთ და წავიკითხავთ,
რას პასუხობს.

## დიალოგი მარკირებაში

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

- `modal_width`/`modal_height` ფანჯრის ზომას ადგენს; საბაზო კლასი მას ცენტრში ათავსებს.
- თუ `buttons:` ხაზი არ არის, დიალოგი ქვემოთ აჩვენებს ღილაკებს *OK* და *გაუქმება*.
- Tab მართვის ელემენტებს ხის რიგით გადის, დიალოგის საკუთარ ღილაკებს ბოლოს. Alt+ასო გადადის იმ მართვის ელემენტზე,
  რომლის წარწერაშიც ეს ასო ნიშნით `~` არის აღნიშნული.

## მართვის ელემენტები

| მართვის ელემენტი | რას შეიცავს |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, გადატანილი პარამეტრით `wrap: True`; ფოკუსს არასოდეს იღებს |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | წარწერა, რომლის ასო `~X~` ფოკუსს გადაიტანს მის ელემენტზე `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | ტექსტის ერთი ხაზი, `value`; `password: True` აჩვენებს სიმბოლოს `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` და არასავალდებულო ისტორიის ღილაკი ერთ რიგში; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` ბიტების სიმრავლეა, ბიტი *i* ელემენტისთვის *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` არჩეულის ინდექსია |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; აგზავნის მოვლენას `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` და `cursor` |

ერთრიგიანი მართვის ელემენტები (`Label`, `InputLine`, `Field`, `StaticText`) ნაგულისხმევად ერთი რიგის სიმაღლისაა;
მათ ქვეშ `height: 1` არ დაწეროთ.

### ისტორია

`history_id` ველზე `Field` ამატებს ღილაკს `▐↓▌`, რომელიც ჩამოშლის იმავე id-ის ველებში ადრე აკრეფილ ხაზებს. *OK*
ხაზს იმახსოვრებს, *გაუქმება* — არა. id-ები ჩვეულებრივი სტრიქონებია, საერთო ყველა დიალოგისთვის:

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

ისტორიის ნაცვლად ფიქსირებული სია: ველის `choices` Python-იდან დააყენეთ (`self.target.choices = ["/", "/tmp"]`).

## ღილაკები

`buttons:` ირჩევს, ღილაკების რომელ რიგს აჩვენებს დიალოგი:

| `buttons` | რიგი | პასუხები |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (ნაგულისხმევი) | OK, გაუქმება | `accept()`, `None` |
| `"ok-cancel-help"` | OK, გაუქმება, ცნობარი | როგორც ზემოთ |
| `"yes-no"` | დიახ, არა | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | დიახ, არა, გაუქმება | `True`, `False`, `None` |
| `"none"` | არაფერი | რასაც დიალოგის საკუთარი ღილაკები იტყვის |

სხვა ღილაკები: დაწერეთ `buttons: "none"`, საკუთარი ღილაკები ჩასვით ვიჯეტში
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) და ჩამოთვალეთ სიაში
`buttons_row`, რათა ფოკუსის რიგში ბოლოს მოხვდნენ.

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

- `default: True` არის ღილაკი, რომელსაც Enter აჭერს, სადაც არ უნდა იყოს ფოკუსი.
- `command:` აიძულებს ღილაკს, დაწკაპუნების გაგზავნის ნაცვლად ბრძანება მოითხოვოს, როგორც ამას მისი ღილაკი
  კლავიატურაზე გააკეთებდა.
- `prompt` არის შეტყობინება ღილაკების ზემოთ; ჩანს მხოლოდ მაშინ, როცა ცარიელი არ არის.

## დიალოგის გაშვება

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) აჩვენებს დიალოგს და მისი
დახურვისას აბრუნებს მის პასუხს. **დამმუშავებელი მას იწყებს და ბრუნდება; არასოდეს ელოდება (await)**, რადგან
დამმუშავებელს უჭირავს ის ციკლი, რომელიც დიალოგს დახატავდა. თუ სცადეთ, `execute()` გამონაკლისს აგდებს.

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

შეტყობინების ფანჯარას საკუთარი დოკუმენტი არ სჭირდება:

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

## Python-ში აგებული დიალოგი, ეკრანის გარეშე (headless) გაშვებული

იგივე მარკირების გარეშეც მუშაობს. დიალოგის შვილები ინარჩუნებენ მათთვის მიცემულ გეომეტრიას:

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

## ვალიდაცია

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) იკითხება მანამ, სანამ *OK* დიალოგს
დახურავს. დააბრუნეთ False, რომ დიალოგი ღია დარჩეს მომხმარებლის აკრეფილით; მიზეზი თავად თქვით.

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

დახურვამდე კითხვა (Esc, დახურვის ხატულა, დაწკაპუნება გარეთ) არის
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) და
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), იგივე წყვილი, რაც
ფანჯარას აქვს (იხ. [ფანჯრები და მენიუები](10-windows-and-menus.md#დახურვამდე-კითხვა)).

Python-იდან [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) დიალოგს ამ პასუხით
ხურავს.

## ოთხი წესი

- **დამმუშავებელი დიალოგს იწყებს; მას არ ელოდება.** `self.spawn(self.work())`, შემდეგ `await dialog.execute()`
  მეთოდის `work` შიგნით.
- **დიალოგის გეომეტრია მიბმულია.** დააყენეთ `modal_width`/`modal_height`, არასოდეს `width`/`height`: ლიტერალური
  ზომა დიალოგის ჩვენებისას მთელ ეკრანზე გადაიწერება, ხოლო საბაზო კლასის მიბმაზე მინიჭება გამონაკლისს აგდებს.
- **წარმოებული დიალოგის მართვის ელემენტები ხეში საბაზო კლასის ღილაკების შემდეგ მოდის.** `Dialog` თავის ღილაკებს
  ფოკუსის რიგის ბოლოში გადაიტანს; საკუთარი ღილაკების მქონე დიალოგი მათ სიაში `buttons_row` ჩამოთვლის.
- **ეფექტები იწერება მეთოდში `mounted()` და არა მეთოდში `__init__`**, რადგან დიალოგი დახურვისას იხსნება და ეს მათ აუქმებს.

## განლაგებები

განლაგება თავის შვილებს თავად ათავსებს; ისინი თვისებებს `x`/`y`/`anchors` არ იღებენ. ყოველი შვილი ადგილს სტილის
მინიშნებებით ითხოვს: `basis` (უჯრები), `grow` (დარჩენილის წილი, ნაგულისხმევად 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` და `StackLayout` მდებარეობს საქაღალდეში `navml/widgets/layout/`.
