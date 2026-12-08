<!-- source: 6b5688c2e2ed -->
# Elkarrizketa-koadroak eta kontrolak

Elkarrizketa-koadroa [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog) bat da: koadro markoduna, erdiratua eta modala, botoi-errenkada bat eta erantzun bat dituena. Orri honetan bat eraiki, exekutatu eta haren erantzuna irakurtzen da.

## Elkarrizketa-koadro bat markaketan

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

- `modal_width`/`modal_height` propietateek koadroaren tamaina ezartzen dute; oinarrizko klaseak erdiratzen du.
- `buttons:` lerrorik gabe, elkarrizketa-koadroak *Ados* eta *Utzi* botoiak erakusten ditu, behean.
- Tab teklak kontrolak zuhaitzaren ordenan zeharkatzen ditu, eta elkarrizketa-koadroaren beraren botoiak azkenik. Alt+letra teklak letra hori `~` bidez markatzen duen epigrafea duen kontrolera eramaten du.

## Kontrolak

| Kontrola | Zer gordetzen duen |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, `wrap: True` jarrita itzulbiratua; ez du inoiz fokurik hartzen |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | epigrafe bat, zeinaren `~X~` letrak fokua bere `link` kontrolari ematen dion |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | testu-lerro bat, `value`; `password: True` jarrita `*` erakusten du |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label` bat, `InputLine` bat eta aukerako historia-botoi bat, errenkada batean; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` bit-multzo bat da, *i* bita *i* elementuarena |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` aukeratutako indizea da |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; `ClickEvent` igortzen du |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` eta `cursor` bat |

Errenkada bakarreko kontrolak (`Label`, `InputLine`, `Field`, `StaticText`) errenkada bateko altuerakoak dira lehenespenez; ez idatzi `height: 1` haien azpian.

### Historia

`Field` batean `history_id` jartzeak `▐↓▌` botoi bat gehitzen du, id hori duten eremuetan lehenago idatzitako lerroak zabaltzen dituena. *Ados* botoiak lerroa gordetzen du; *Utzi* botoiak ez. Id-ak elkarrizketa-koadroen artean partekatutako kate soilak dira:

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

Historiaren ordez zerrenda finko bat nahi bada, ezarri eremuaren `choices` Pythonetik (`self.target.choices = ["/", "/tmp"]`).

## Botoiak

`buttons:` propietateak elkarrizketa-koadroak erakusten duen errenkada aukeratzen du:

| `buttons` | Errenkada | Erantzunak |
|---|---|---|
| `"ok"` | Ados | `accept()` |
| `"ok-cancel"` (lehenetsia) | Ados, Utzi | `accept()`, `None` |
| `"ok-cancel-help"` | Ados, Utzi, Laguntza | goian bezala |
| `"yes-no"` | Bai, Ez | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Bai, Ez, Utzi | `True`, `False`, `None` |
| `"none"` | ezer ez | elkarrizketa-koadroaren beraren botoiek esaten dutena |

Beste botoi batzuk nahi badituzu, idatzi `buttons: "none"`, jarri zure botoiak [`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) batean eta zerrendatu `buttons_row` propietatean, tabulazio-ordenan azkenak izan daitezen.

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

- `default: True` duen botoia da Enter teklak sakatzen duena, fokua edonon dagoela ere.
- `command:` propietateak botoiak komando bat eskatzea eragiten du, bere teklak egingo lukeen bezala, klik bat igorri beharrean.
- `prompt` botoien gaineko mezua da; hutsik ez dagoen bitartean bakarrik erakusten da.

## Elkarrizketa-koadro bat exekutatzea

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) metodoak elkarrizketa-koadroa erakusten du, eta ixten denean haren erantzuna itzultzen du. **Kudeatzaile batek abiarazi eta itzuli egiten du; ez da inoiz haren zain geratzen (await)**, kudeatzaileak elkarrizketa-koadroa margotuko lukeen begizta hartuta baitauka. `execute()` metodoak salbuespena jaurtitzen du saiatzen bazara.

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

Mezu-koadro batek ez du bere dokumenturik behar:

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

## Pythonen eraikitako elkarrizketa-koadro bat, pantailarik gabe exekutatua

Gauza bera markaketarik batere gabe ere badabil. Elkarrizketa-koadro baten haurrek ematen zaien geometria gordetzen dute:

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

## Balidazioa

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) metodoari galdetzen zaio *Ados* botoiak elkarrizketa-koadroa itxi aurretik. Itzuli False erabiltzaileak idatzitakoarekin irekita mantentzeko; arrazoia zuk zeuk eman behar duzu.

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

Baztertze baten aurretik galdetzea (Esc, ixteko ikonoa, kanpoaldean klik egitea) [`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) eta [`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close) metodoen lana da, leiho batek duen bikote bera (ikus [Leihoak eta menuak](10-windows-and-menus.md#itxi-aurretik-galdetzea)).

Pythonetik, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) metodoak elkarrizketa-koadroa erantzun horrekin ixten du.

## Lau arau

- **Kudeatzaile batek elkarrizketa-koadro bat abiarazten du; ez da haren zain geratzen.** `self.spawn(self.work())`, eta gero `await dialog.execute()` `work` barruan.
- **Elkarrizketa-koadro baten geometria lotuta dago.** Ezarri `modal_width`/`modal_height`, inoiz ez `width`/`height`: tamaina literal bat pantaila osoarekin gainidazten da elkarrizketa-koadroa erakusten denean, eta oinarrizko klasearen loturaren gainean esleitzeak salbuespena jaurtitzen du.
- **Eratorritako elkarrizketa-koadro baten kontrolak bere oinarriaren botoien ondoren datoz zuhaitzean.** `Dialog` klaseak bere botoiak tabulazio-ordenaren amaierara eramaten ditu; botoi propioak dituen elkarrizketa-koadro batek `buttons_row` propietatean zerrendatzen ditu.
- **Efektuak `mounted()` metodoan doaz, ez `__init__` metodoan**, elkarrizketa-koadroa ixten denean kendu egiten baita, eta horrek efektuak deuseztatzen ditu.

## Antolamenduak

Antolamendu batek bere haurrak kokatzen ditu; haurrek ez dute `x`/`y`/`anchors` hartzen. Haur bakoitzak lekua eskatzen du estilo-iradokizunen bidez: `basis` (gelaxkak), `grow` (geratzen denetik dagokion zatia, 1 lehenespenez).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` eta `StackLayout` `navml/widgets/layout/` karpetan daude.
