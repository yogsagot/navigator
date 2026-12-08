<!-- source: 6b5688c2e2ed -->
# Dialógové okná a ovládacie prvky

Dialógové okno je [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): orámované, vycentrované
modálne okno s radom tlačidiel a odpoveďou. Táto stránka jedno zostaví, spustí a prečíta, čo odpovie.

## Dialógové okno v značkovaní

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

- `modal_width`/`modal_height` určujú veľkosť okna; základná trieda ho vycentruje.
- Bez riadku `buttons:` zobrazí dialógové okno dole tlačidlá OK a Zrušiť.
- Tab prechádza ovládacími prvkami v poradí stromu, vlastné tlačidlá dialógového okna sú posledné. Alt+písmeno
  presunie fokus na ovládací prvok, ktorého popis má toto písmeno označené znakom `~`.

## Ovládacie prvky

| Ovládací prvok | Čo obsahuje |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, zalomený pri `wrap: True`; nikdy nedostane fokus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | popis, ktorého písmeno `~X~` presunie fokus na jeho `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | jeden riadok textu, `value`; `password: True` zobrazuje `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` a voliteľné tlačidlo histórie v jednom riadku; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` je množina bitov, bit *i* pre položku *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` je index vybranej položky |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emituje `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` a `cursor` |

Jednoriadkové ovládacie prvky (`Label`, `InputLine`, `Field`, `StaticText`) majú predvolene výšku jedného riadku;
nepíšte pod ne `height: 1`.

### História

`history_id` na `Field` pridá tlačidlo `▐↓▌`, ktoré rozbalí riadky zadané predtým do polí s týmto id. OK riadok
zaznamená, Zrušiť nie. Id sú obyčajné reťazce zdieľané medzi dialógovými oknami:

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

Pevný zoznam namiesto histórie: nastavte poľu `choices` z Pythonu (`self.target.choices = ["/", "/tmp"]`).

## Tlačidlá

`buttons:` vyberá rad tlačidiel, ktorý dialógové okno zobrazí:

| `buttons` | Rad | Odpovede |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (predvolené) | OK, Zrušiť | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Zrušiť, Pomoc | ako vyššie |
| `"yes-no"` | Áno, Nie | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Áno, Nie, Zrušiť | `True`, `False`, `None` |
| `"none"` | nič | čokoľvek povedia vlastné tlačidlá dialógového okna |

Iné tlačidlá: napíšte `buttons: "none"`, vložte vlastné do
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) a uveďte ich v `buttons_row`,
aby boli v poradí tabulátora posledné.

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

- `default: True` je tlačidlo, ktoré stlačí Enter, nech je fokus kdekoľvek.
- `command:` spôsobí, že tlačidlo namiesto emitovania kliknutia požiada o príkaz, ako by to urobil jeho kláves.
- `prompt` je správa nad tlačidlami; zobrazuje sa, len kým nie je prázdna.

## Spustenie dialógového okna

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) zobrazí dialógové okno a po
jeho zatvorení vráti odpoveď. **Obsluha ho spustí a skončí; nikdy naň nečaká (await)**, pretože obsluha drží slučku,
ktorá by dialógové okno vykreslila. Ak to skúsite, `execute()` vyvolá výnimku.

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

Okno so správou nepotrebuje vlastný dokument:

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

## Dialógové okno zostavené v Pythone, spustené bez obrazovky

To isté funguje aj úplne bez značkovania. Potomkovia dialógového okna si ponechávajú geometriu, ktorú dostanú:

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

## Validácia

Na [`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) sa dialógové okno opýta predtým,
ako ho OK zatvorí. Vráťte False, aby zostalo otvorené s tým, čo používateľ zadal; prečo, povedzte sami.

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

Otázku pred zrušením (Esc, ikona zatvorenia, kliknutie mimo) riešia
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) a
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), rovnaká dvojica, akú má
okno (pozri [Okná a ponuky](10-windows-and-menus.md#otázka-pred-zatvorením)).

Z Pythonu zatvorí dialógové okno s danou odpoveďou
[`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose).

## Štyri pravidlá

- **Obsluha dialógové okno spustí; nečaká naň.** `self.spawn(self.work())`, potom `await dialog.execute()` vo vnútri
  `work`.
- **Geometria dialógového okna je naviazaná.** Nastavte `modal_width`/`modal_height`, nikdy `width`/`height`:
  doslovná veľkosť sa pri zobrazení dialógového okna prepíše na celú obrazovku a priradenie cez väzbu základnej triedy
  vyvolá výnimku.
- **Ovládacie prvky odvodeného dialógového okna sú v strome za tlačidlami jeho základnej triedy.** `Dialog` presúva
  vlastné tlačidlá na koniec poradia tabulátora; dialógové okno s vlastnými tlačidlami ich uvádza v `buttons_row`.
- **Efekty patria do `mounted()`, nie do `__init__`**, pretože dialógové okno sa pri zatvorení odstráni a tým sa
  efekty zrušia.

## Rozloženia

Rozloženie umiestňuje svojich potomkov; tí nemajú `x`/`y`/`anchors`. Každý potomok si o miesto povie štýlovými
pokynmi: `basis` (bunky), `grow` (podiel zo zvyšku, predvolene 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` a `StackLayout` sú v `navml/widgets/layout/`.
