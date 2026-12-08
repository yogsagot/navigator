<!-- source: 6b5688c2e2ed -->
# Dijaloški okviri i kontrole

Dijaloški okvir je [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): uokviren, centriran,
modalni okvir s retkom gumba i odgovorom. Ova stranica gradi jedan, pokreće ga i čita što odgovara.

## Dijaloški okvir u označavanju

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

- `modal_width`/`modal_height` određuju veličinu okvira; osnovna klasa ga centrira.
- Bez retka `buttons:` dijaloški okvir prikazuje OK i *Odustani*, pri dnu.
- Tab prolazi kontrolama redoslijedom stabla, a vlastiti gumbi dijaloškog okvira dolaze posljednji. Alt+slovo doseže
  kontrolu čiji natpis to slovo označava s `~`.

## Kontrole

| Kontrola | Što sadrži |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, prelomljen uz `wrap: True`; nikad ne dobiva fokus |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | natpis čije slovo `~X~` daje fokus njegovu `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | jedan redak teksta, `value`; `password: True` prikazuje `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` i neobavezni gumb povijesti u jednom retku; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` je skup bitova, bit *i* za stavku *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` je indeks odabrane stavke |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emitira `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` i `cursor` |

Jednoretčane kontrole (`Label`, `InputLine`, `Field`, `StaticText`) prema zadanim su postavkama visoke jedan redak;
ne pišite `height: 1` ispod njih.

### Povijest

`history_id` na `Field` dodaje gumb `▐↓▌` koji spušta popis redaka ranije upisanih u polja s tim id-om. OK bilježi
redak; *Odustani* ne. Id-ovi su obični nizovi znakova koje dijele svi dijaloški okviri:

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

Nepromjenjiv popis umjesto povijesti: postavite polju `choices` iz Pythona (`self.target.choices = ["/", "/tmp"]`).

## Gumbi

`buttons:` bira redak koji dijaloški okvir prikazuje:

| `buttons` | Redak | Odgovori |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (zadano) | OK, Odustani | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Odustani, Pomoć | kao gore |
| `"yes-no"` | Da, Ne | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Da, Ne, Odustani | `True`, `False`, `None` |
| `"none"` | ništa | što god kažu vlastiti gumbi dijaloškog okvira |

Drugi gumbi: napišite `buttons: "none"`, stavite vlastite u
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) i navedite ih u `buttons_row`,
kako bi došli posljednji u redoslijedu tipke Tab.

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

- `default: True` je gumb koji Enter pritišće gdje god bio fokus.
- `command:` tjera gumb da zatraži naredbu, kao što bi to učinila njegova tipka, umjesto da emitira klik.
- `prompt` je poruka iznad gumba; prikazuje se samo dok nije prazna.

## Pokretanje dijaloškog okvira

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) prikazuje dijaloški okvir i
vraća njegov odgovor kad se zatvori. **Rukovatelj ga pokreće i vraća se; nikad ga ne čeka (await)**, jer rukovatelj
drži petlju koja bi iscrtala dijaloški okvir. `execute()` baca iznimku ako to pokušate.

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

Okviru s porukom ne treba vlastiti dokument:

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

## Dijaloški okvir izgrađen u Pythonu, pokrenut bez zaslona

Isto radi i bez ikakvog označavanja. Djeca dijaloškog okvira zadržavaju geometriju koju dobiju:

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

## Provjera valjanosti

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) se poziva prije nego što OK zatvori
dijaloški okvir. Vratite False da ostane otvoren s onim što je korisnik upisao; razlog navedite sami.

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

Pitanje prije odbacivanja (Esc, ikona zatvaranja, klik izvan okvira) čine
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) i
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), isti par koji ima i
prozor (vidi [Prozori i izbornici](10-windows-and-menus.md#pitanje-prije-zatvaranja)).

Iz Pythona [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) zatvara dijaloški
okvir s tim odgovorom.

## Četiri pravila

- **Rukovatelj pokreće dijaloški okvir; ne čeka ga.** `self.spawn(self.work())`, a zatim `await dialog.execute()`
  unutar `work`.
- **Geometrija dijaloškog okvira je vezana.** Postavite `modal_width`/`modal_height`, nikad `width`/`height`:
  doslovna veličina prepisuje se na cijeli zaslon kad se dijaloški okvir prikaže, a dodjela preko vezanja osnovne
  klase baca iznimku.
- **Kontrole izvedenog dijaloškog okvira dolaze u stablu nakon gumba osnovne klase.** `Dialog` premješta vlastite
  gumbe na kraj redoslijeda tipke Tab; dijaloški okvir s vlastitim gumbima navodi ih u `buttons_row`.
- **Efekti idu u `mounted()`, ne u `__init__`**, jer se dijaloški okvir pri zatvaranju uklanja, a to ih poništava.

## Rasporedi

Raspored smješta svoju djecu; ona ne uzimaju `x`/`y`/`anchors`. Svako dijete traži prostor stilskim naznakama:
`basis` (ćelije), `grow` (udio u onome što preostane, zadano 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` i `StackLayout` nalaze se u `navml/widgets/layout/`.
