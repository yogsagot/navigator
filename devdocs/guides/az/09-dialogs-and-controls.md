<!-- source: 6b5688c2e2ed -->
# Dialoqlar və idarəetmə elementləri

Dialoq [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)-dur: çərçivəli, ekranın mərkəzində
duran modal pəncərə, bir sıra düymələri və cavabı var. Bu səhifədə bir dialoq qurulur, işə salınır və onun cavabı
oxunur.

## Nişanlamada dialoq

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

- `modal_width`/`modal_height` pəncərənin ölçüsünü verir; baza sinfi onu mərkəzə yerləşdirir.
- `buttons:` sətri olmayanda dialoq aşağıda OK və *Ləğv et* düymələrini göstərir.
- Tab idarəetmə elementlərini ağacdakı sıra ilə keçir, dialoqun öz düymələri sonda gəlir. Alt+hərf başlığında həmin
  hərfi `~` ilə işarələyən idarəetmə elementinə keçir.

## İdarəetmə elementləri

| İdarəetmə elementi | Nə saxlayır |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` ilə sətirlərə bölünür; heç vaxt fokus almır |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | `~X~` hərfi öz `link`-inə fokus verən başlıq |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | bir sətir mətn, `value`; `password: True` `*` göstərir |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | bir sırada `Label`, `InputLine` və istəyə bağlı tarixçə düyməsi; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` bit çoxluğudur, *i* elementi üçün *i* biti |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` seçilmiş indeksdir |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` göndərir |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` və `cursor` |

Bir sətirlik idarəetmə elementləri (`Label`, `InputLine`, `Field`, `StaticText`) standart olaraq bir sətir
hündürlüyündədir; onlara `height: 1` yazmayın.

### Tarixçə

`Field`-dəki `history_id` `▐↓▌` düyməsini əlavə edir; o, həmin id-li sahələrə əvvəllər yazılmış sətirləri açılan
siyahıda göstərir. OK sətri yadda saxlayır, *Ləğv et* saxlamır. Id-lər dialoqlar arasında paylaşılan adi sətirlərdir:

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

Tarixçə əvəzinə sabit siyahı üçün sahənin `choices` xassəsini Python-dan təyin edin
(`self.target.choices = ["/", "/tmp"]`).

## Düymələr

`buttons:` dialoqun göstərdiyi düymə sırasını seçir:

| `buttons` | Sıra | Cavablar |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (standart) | OK, Ləğv et | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Ləğv et, Kömək | yuxarıdakı kimi |
| `"yes-no"` | Bəli, Xeyr | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Bəli, Xeyr, Ləğv et | `True`, `False`, `None` |
| `"none"` | heç nə | dialoqun öz düymələri nə deyirsə |

Başqa düymələr üçün `buttons: "none"` yazın, öz düymələrinizi
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)-a qoyun və onları `buttons_row`
siyahısında sadalayın ki, Tab sırasında sonda gəlsinlər.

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

- `default: True` fokus harada olursa olsun Enter-in basdığı düymədir.
- `command:` düymənin klik göndərmək əvəzinə, öz düyməsi kimi, əmr istəməsini təmin edir.
- `prompt` düymələrin üstündəki mesajdır; yalnız boş olmadıqda görünür.

## Dialoqu işə salmaq

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) dialoqu göstərir və o
bağlananda cavabını qaytarır. **Emaledici onu işə salır və qayıdır; heç vaxt onu gözləmir (await etmir)**, çünki
emaledici dialoqu çəkəcək dövrü tutub saxlayır. Bunu etməyə cəhd etsəniz, `execute()` istisna atır.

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

Mesaj pəncərəsinə ayrıca sənəd lazım deyil:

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

## Python-da qurulan, ekransız işləyən dialoq

Eyni şey heç bir nişanlama olmadan da işləyir. Dialoqun uşaq elementləri onlara verilən həndəsəni saxlayır:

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

## Yoxlama

OK dialoqu bağlamazdan əvvəl [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) soruşulur.
Dialoqu istifadəçinin yazdıqları ilə açıq saxlamaq üçün False qaytarın; səbəbini özünüz bildirin.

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

İmtinadan (Esc, bağlama işarəsi, kənara klik) əvvəl soruşmaq
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) və
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) ilə edilir; bu,
pəncərədəki eyni cütlükdür (bax: [Pəncərələr və menyular](10-windows-and-menus.md#bağlamazdan-əvvəl-soruşmaq)).

Python-dan [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) dialoqu həmin cavabla
bağlayır.

## Dörd qayda

- **Emaledici dialoqu işə salır; onu gözləmir.** `self.spawn(self.work())`, sonra `work` daxilində
  `await dialog.execute()`.
- **Dialoqun həndəsəsi bağlanmışdır.** `width`/`height` deyil, `modal_width`/`modal_height` təyin edin: hərfi ölçü
  dialoq göstəriləndə tam ekranla əvəz olunur, baza sinfinin bağlaması üzərinə mənimsətmə isə istisna atır.
- **Törəmə dialoqun idarəetmə elementləri ağacda baza sinfinin düymələrindən sonra gəlir.** `Dialog` öz düymələrini
  Tab sırasının sonuna keçirir; öz düymələri olan dialoq onları `buttons_row`-da sadalayır.
- **Effektlər `__init__`-də deyil, `mounted()`-də yazılır**, çünki dialoq bağlananda ağacdan çıxarılır və bu, effektləri
  ləğv edir.

## Yerləşmələr

Yerləşmə (layout) öz uşaqlarını yerləşdirir; onlar `x`/`y`/`anchors` almır. Hər uşaq üslub ipucları ilə yer istəyir:
`basis` (xanalarla), `grow` (qalan yerdən pay, standart olaraq 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` və `StackLayout` `navml/widgets/layout/` qovluğundadır.
