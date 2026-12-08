<!-- source: 6b5688c2e2ed -->
# Okna dialogowe i kontrolki

Okno dialogowe to [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): modalne okno w ramce,
wyśrodkowane, z rzędem przycisków i odpowiedzią. Na tej stronie budujemy jedno, uruchamiamy je i odczytujemy, co
odpowiada.

## Okno dialogowe w znacznikach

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

- `modal_width`/`modal_height` ustalają rozmiar okna; klasa bazowa je wyśrodkowuje.
- Bez wiersza `buttons:` okno dialogowe pokazuje na dole OK i Anuluj.
- Tab przechodzi przez kontrolki w kolejności drzewa, a własne przyciski okna dialogowego są na końcu. Alt+litera
  przenosi do kontrolki, której podpis oznacza tę literę znakami `~`.

## Kontrolki

| Kontrolka | Co przechowuje |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, zawijany przy `wrap: True`; nigdy nie dostaje fokusu |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | podpis, którego litera `~X~` przenosi fokus na jego `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | jeden wiersz tekstu, `value`; `password: True` pokazuje `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | `Label`, `InputLine` i opcjonalny przycisk historii w jednym rzędzie; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` to zbiór bitów, bit *i* dla pozycji *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` to indeks wybranej pozycji |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emituje `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` i `cursor` |

Kontrolki jednowierszowe (`Label`, `InputLine`, `Field`, `StaticText`) mają domyślnie jeden wiersz wysokości; nie
pisz pod nimi `height: 1`.

### Historia

`history_id` w `Field` dodaje przycisk `▐↓▌`, który rozwija wiersze wpisane wcześniej w pola o tym identyfikatorze. OK
zapisuje wiersz, Anuluj nie. Identyfikatory to zwykłe napisy, wspólne dla wszystkich okien dialogowych:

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

Stała lista zamiast historii: ustaw `choices` pola z poziomu Pythona (`self.target.choices = ["/", "/tmp"]`).

## Przyciski

`buttons:` wybiera rząd, który pokazuje okno dialogowe:

| `buttons` | Rząd | Odpowiedzi |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (domyślnie) | OK, Anuluj | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Anuluj, Pomoc | jak wyżej |
| `"yes-no"` | Tak, Nie | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Tak, Nie, Anuluj | `True`, `False`, `None` |
| `"none"` | nic | to, co mówią własne przyciski okna dialogowego |

Inne przyciski: napisz `buttons: "none"`, umieść własne w
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) i wymień je w `buttons_row`, aby
były ostatnie w kolejności tabulacji.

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

- `default: True` to przycisk, który naciska Enter, gdziekolwiek jest fokus.
- `command:` sprawia, że przycisk żąda polecenia, tak jak jego klawisz, zamiast emitować kliknięcie.
- `prompt` to komunikat nad przyciskami; jest widoczny tylko wtedy, gdy nie jest pusty.

## Uruchamianie okna dialogowego

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) pokazuje okno dialogowe i
zwraca jego odpowiedź, gdy się zamknie. **Procedura obsługi je uruchamia i wraca; nigdy na nie nie czeka (`await`)**,
ponieważ trzyma pętlę, która miałaby narysować okno dialogowe. `execute()` zgłasza wyjątek, jeśli spróbujesz.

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

Okno komunikatu nie potrzebuje własnego dokumentu:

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

## Okno dialogowe zbudowane w Pythonie, uruchomione bez ekranu

To samo działa w ogóle bez znaczników. Dzieci okna dialogowego zachowują geometrię, którą im nadano:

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

## Walidacja

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) jest pytane, zanim OK zamknie okno
dialogowe. Zwróć False, aby zostało otwarte z tym, co wpisał użytkownik; powód podaj sam.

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

Pytanie przed odrzuceniem okna (Esc, ikona zamknięcia, kliknięcie poza nim) to
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) i
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), ta sama para, którą ma
okno (zob. [Okna i menu](10-windows-and-menus.md#pytanie-przed-zamknięciem)).

Z poziomu Pythona [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) zamyka okno
dialogowe z tą odpowiedzią.

## Cztery zasady

- **Procedura obsługi uruchamia okno dialogowe; nie czeka na nie.** `self.spawn(self.work())`, a potem
  `await dialog.execute()` wewnątrz `work`.
- **Geometria okna dialogowego jest powiązana.** Ustawiaj `modal_width`/`modal_height`, nigdy `width`/`height`:
  dosłowny rozmiar zostaje przy pokazaniu okna nadpisany pełnym ekranem, a przypisanie w miejsce wiązania klasy bazowej
  zgłasza wyjątek.
- **Kontrolki pochodnego okna dialogowego są w drzewie po przyciskach klasy bazowej.** `Dialog` przenosi własne
  przyciski na koniec kolejności tabulacji; okno dialogowe z własnymi przyciskami wymienia je w `buttons_row`.
- **Efekty należą do `mounted()`, nie do `__init__`**, ponieważ okno dialogowe jest usuwane przy zamknięciu, a to je
  likwiduje.

## Układy

Układ rozmieszcza swoje dzieci; nie dostają one `x`/`y`/`anchors`. Każde dziecko prosi o miejsce wskazówkami stylu:
`basis` (komórki), `grow` (udział w tym, co zostało, domyślnie 1).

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

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` i `StackLayout` znajdują się w
`navml/widgets/layout/`.
