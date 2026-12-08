<!-- source: 6b5688c2e2ed -->
# کادرهای گفتگو و کنترل‌ها

کادر گفتگو یک [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) است: کادری مودال، قاب‌دار و
در وسط صفحه، با ردیفی از دکمه‌ها و یک پاسخ. این صفحه کادری می‌سازد، آن را اجرا می‌کند و پاسخش را می‌خواند.

## کادر گفتگو در نشانه‌گذاری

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

- `modal_width`/`modal_height` اندازهٔ کادر را تعیین می‌کنند؛ کلاس پایه آن را در وسط می‌گذارد.
- بدون سطر `buttons:`، کادر گفتگو دکمه‌های «تأیید» و «لغو» را در پایین نشان می‌دهد.
- `Tab` به ترتیب درخت از میان کنترل‌ها می‌گذرد و دکمه‌های خود کادر گفتگو آخر از همه می‌آیند. `Alt`+حرف به کنترلی
  می‌رسد که عنوانش آن حرف را با `~` مشخص کرده است.

## کنترل‌ها

| کنترل | چه چیزی را نگه می‌دارد |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`، که با `wrap: True` شکسته می‌شود؛ هرگز فوکوس نمی‌گیرد |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | عنوانی که حرف `~X~` آن، `link` آن را فوکوس می‌دهد |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | یک سطر متن، `value`؛ با `password: True` نویسهٔ `*` نشان می‌دهد |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | یک `Label`، یک `InputLine` و یک دکمهٔ تاریخچهٔ اختیاری در یک ردیف؛ `value`، `label_text`، `label_width`، `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`؛ `value` یک مجموعهٔ بیتی است، بیت *i* برای گزینهٔ *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`؛ `value` اندیس گزینهٔ انتخاب‌شده است |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`، `default`، `command`؛ رویداد `ClickEvent` را می‌فرستد |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` و یک `cursor` |

کنترل‌های یک‌سطری (`Label`، `InputLine`، `Field`، `StaticText`) به‌طور پیش‌فرض یک سطر ارتفاع دارند؛ زیر آن‌ها
`height: 1` ننویسید.

### تاریخچه

`history_id` روی یک `Field` دکمهٔ `▐↓▌` را می‌افزاید که سطرهایی را که پیش‌تر در فیلدهای همان شناسه تایپ شده‌اند
باز می‌کند. «تأیید» سطر را ثبت می‌کند و «لغو» نه. شناسه‌ها رشته‌های سادهٔ متنی‌اند و میان کادرهای گفتگو مشترک‌اند:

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

به جای تاریخچه، یک فهرست ثابت: `choices` فیلد را از Python تنظیم کنید (`self.target.choices = ["/", "/tmp"]`).

## دکمه‌ها

`buttons:` ردیفی را که کادر گفتگو نشان می‌دهد انتخاب می‌کند:

| `buttons` | ردیف | پاسخ‌ها |
|---|---|---|
| `"ok"` | تأیید | `accept()` |
| `"ok-cancel"` (پیش‌فرض) | تأیید، لغو | `accept()`، `None` |
| `"ok-cancel-help"` | تأیید، لغو، راهنما | مانند بالا |
| `"yes-no"` | بله، خیر | `True`، `False`؛ `Esc` پاسخ `None` |
| `"yes-no-cancel"` | بله، خیر، لغو | `True`، `False`، `None` |
| `"none"` | هیچ | هر آنچه دکمه‌های خود کادر گفتگو بگویند |

دکمه‌های دیگر: `buttons: "none"` بنویسید، دکمه‌های خودتان را در یک
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) بگذارید و آن‌ها را در
`buttons_row` فهرست کنید تا در ترتیب `Tab` آخر بیایند.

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

- `default: True` دکمه‌ای است که `Enter` آن را فشار می‌دهد، فوکوس هر جا که باشد.
- `command:` باعث می‌شود دکمه به جای فرستادن کلیک، مانند کلیدش، یک فرمان درخواست کند.
- `prompt` پیامی است بالای دکمه‌ها؛ فقط تا وقتی خالی نیست نشان داده می‌شود.

## اجرای کادر گفتگو

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) کادر گفتگو را نشان می‌دهد و
وقتی بسته شد پاسخش را برمی‌گرداند. **گرداننده آن را آغاز می‌کند و برمی‌گردد؛ هرگز منتظرش (await) نمی‌ماند**، چون
گرداننده حلقه‌ای را در دست دارد که باید کادر گفتگو را رسم کند. اگر چنین کنید، `execute()` استثنا پرتاب می‌کند.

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

یک کادر پیام به سند جداگانه‌ای نیاز ندارد:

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

## کادر گفتگویی که در Python ساخته و بدون صفحه اجرا می‌شود

همین کار بدون هیچ نشانه‌گذاری‌ای هم ممکن است. فرزندان یک کادر گفتگو هندسه‌ای را که به آن‌ها داده شده نگه می‌دارند:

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

## اعتبارسنجی

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) پیش از آنکه «تأیید» کادر گفتگو را
ببندد پرسیده می‌شود. False برگردانید تا کادر با آنچه کاربر تایپ کرده باز بماند؛ دلیلش را خودتان بگویید.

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

پرسیدن پیش از کنار گذاشتن کادر (`Esc`، نماد بستن، کلیک بیرون از آن) کار
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) و
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) است، همان جفتی که پنجره
دارد (نگاه کنید به [پنجره‌ها و منوها](10-windows-and-menus.md#پرسیدن-پیش-از-بستن)).

از Python، [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) کادر گفتگو را با همان
پاسخ می‌بندد.

## چهار قاعده

- **گرداننده کادر گفتگو را آغاز می‌کند؛ منتظرش نمی‌ماند.** `self.spawn(self.work())`، و سپس
  `await dialog.execute()` درون `work`.
- **هندسهٔ کادر گفتگو پیوند داده شده است.** `modal_width`/`modal_height` را تنظیم کنید، هرگز `width`/`height` را:
  اندازهٔ ثابت هنگام نمایش کادر با تمام صفحه جایگزین می‌شود، و مقداردهی روی پیوند کلاس پایه استثنا پرتاب می‌کند.
- **کنترل‌های کادر گفتگوی مشتق در درخت پس از دکمه‌های کلاس پایه‌اش می‌آیند.** `Dialog` دکمه‌های خودش را به انتهای
  ترتیب `Tab` می‌برد؛ کادر گفتگویی که دکمه‌های خودش را دارد آن‌ها را در `buttons_row` فهرست می‌کند.
- **اثرها در `mounted()` جای دارند، نه در `__init__`**، زیرا کادر گفتگو هنگام بسته شدن برداشته می‌شود و این کار
  اثرهایش را از بین می‌برد.

## چیدمان‌ها

چیدمان فرزندانش را جای می‌دهد؛ آن‌ها `x`/`y`/`anchors` نمی‌گیرند. هر فرزند با راهنماهای سبک فضا درخواست می‌کند:
`basis` (به خانه) و `grow` (سهم از فضای باقی‌مانده، به‌طور پیش‌فرض 1).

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

`HorizontalLayout`، `VerticalLayout`، `GridLayout`، `DockLayout` و `StackLayout` در `navml/widgets/layout/` هستند.
