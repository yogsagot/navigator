<!-- source: 6b5688c2e2ed -->
# Párbeszédablakok és vezérlőelemek

A párbeszédablak egy [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): keretes, középre
igazított, modális doboz egy gombsorral és egy válasszal. Ez az oldal felépít egyet, lefuttatja, és kiolvassa, mit
válaszol.

## Párbeszédablak jelölésben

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

- A `modal_width`/`modal_height` adja meg a doboz méretét; az alaposztály középre igazítja.
- `buttons:` sor nélkül a párbeszédablak alul OK és Mégse gombot mutat.
- A Tab a fa sorrendjében járja végig a vezérlőelemeket, a párbeszédablak saját gombjai utoljára jönnek. Az Alt+betű
  ahhoz a vezérlőelemhez visz, amelynek felirata `~` jellel jelöli meg azt a betűt.

## Vezérlőelemek

| Vezérlőelem | Mit tárol |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` esetén tördelve; sosem kap fókuszt |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | felirat, amelynek `~X~` betűje a `link` vezérlőelemre viszi a fókuszt |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | egy sor szöveg, `value`; `password: True` esetén `*` jelenik meg |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | egy `Label`, egy `InputLine` és egy választható előzménygomb egy sorban; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; a `value` bithalmaz, az *i*. bit az *i*. elemé |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; a `value` a választott elem indexe |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` eseményt küld |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` és egy `cursor` |

Az egysoros vezérlőelemek (`Label`, `InputLine`, `Field`, `StaticText`) alapértelmezésben egy sor magasak; ne írjon
alájuk `height: 1` sort.

### Előzmények

A `Field` mezőn megadott `history_id` egy `▐↓▌` gombot ad hozzá, amely legördíti az azonos azonosítójú mezőkbe korábban
beírt sorokat. Az OK rögzíti a sort, a Mégse nem. Az azonosítók egyszerű karakterláncok, amelyeken a párbeszédablakok
osztoznak:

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

Előzmények helyett rögzített lista: állítsa be a mező `choices` tulajdonságát Pythonból
(`self.target.choices = ["/", "/tmp"]`).

## Gombok

A `buttons:` választja ki, milyen gombsort mutat a párbeszédablak:

| `buttons` | Gombsor | Válaszok |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (alapértelmezett) | OK, Mégse | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Mégse, Súgó | mint fent |
| `"yes-no"` | Igen, Nem | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Igen, Nem, Mégse | `True`, `False`, `None` |
| `"none"` | semmi | amit a párbeszédablak saját gombjai mondanak |

Más gombokhoz írja be a `buttons: "none"` sort, tegye a saját gombjait egy
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) elembe, és sorolja fel őket a
`buttons_row` tulajdonságban, hogy a tabulátorsorrendben utoljára következzenek.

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

- A `default: True` gombot nyomja meg az Enter, bárhol is van a fókusz.
- A `command:` hatására a gomb kattintási esemény küldése helyett parancsot kér, ahogy a billentyűje tenné.
- A `prompt` a gombok fölötti üzenet; csak akkor látszik, ha nem üres.

## Párbeszédablak futtatása

A [`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) megjeleníti a
párbeszédablakot, és bezáráskor visszaadja a válaszát. **A kezelő elindítja, és visszatér; sosem várja be (await)**,
mert a kezelő foglalja azt az eseményhurkot, amely a párbeszédablakot kirajzolná. Ha mégis megpróbálja, az `execute()`
kivételt dob.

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

Egy üzenetdoboznak nem kell saját dokumentum:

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

## Pythonban épített párbeszédablak, képernyő nélkül futtatva

Ugyanez jelölés nélkül is működik. A párbeszédablak gyermekei megtartják a kapott geometriát:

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

## Érvényesítés

A [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) metódust az OK kérdezi meg, mielőtt
bezárná a párbeszédablakot. Adjon vissza False értéket, hogy az ablak nyitva maradjon a felhasználó által beírtakkal;
az okot Önnek kell közölnie.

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

Az elvetés (Esc, a bezáró ikon, egy kattintás az ablakon kívül) előtti kérdés a
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) és az
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) dolga, ugyanaz a pár,
amely egy ablaknak is van (lásd: [Ablakok és menük](10-windows-and-menus.md#kérdés-bezárás-előtt)).

Pythonból a [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) azzal a válasszal
zárja be a párbeszédablakot.

## Négy szabály

- **A kezelő elindítja a párbeszédablakot; nem várja meg.** `self.spawn(self.work())`, majd a `work` metóduson belül
  `await dialog.execute()`.
- **A párbeszédablak geometriája kötött.** A `modal_width`/`modal_height` tulajdonságot állítsa be, sosem a
  `width`/`height` tulajdonságot: a literális méretet a párbeszédablak megjelenítésekor teljes képernyősre írja felül,
  az alaposztály kötése fölé történő értékadás pedig kivételt dob.
- **Egy leszármaztatott párbeszédablak vezérlőelemei a fában az alaposztály gombjai után jönnek.** A `Dialog` a saját
  gombjait a tabulátorsorrend végére teszi; a saját gombokkal rendelkező párbeszédablak a `buttons_row` tulajdonságban
  sorolja fel őket.
- **Az effektek a `mounted()` metódusba kerülnek, nem az `__init__` metódusba**, mert a párbeszédablakot bezáráskor
  eltávolítják, és ez megszünteti őket.

## Elrendezések

Az elrendezés maga helyezi el a gyermekeit; ezek nem kapnak `x`/`y`/`anchors` értéket. Minden gyermek stílustippekkel
kér helyet: `basis` (cellák), `grow` (a maradék hely részesedése, alapértelmezésben 1).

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

A `HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` és `StackLayout` a `navml/widgets/layout/`
könyvtárban található.
