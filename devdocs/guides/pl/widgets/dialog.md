<!-- source: 1cf80c3f3072 -->
# Dialog

Wyśrodkowane okno modalne w ramce, z rzędem przycisków i odpowiedzią: `TDialog` z Turbo Vision. Każda inna
kontrolka w tej galerii zwykle mieszka w jednym z nich. Okno dialogowe to [Modal](modal.md) z przyciskami.

![Okno dialogowe pytające, czy usunąć plik, z przyciskami Yes i No](../../en/widgets/shots/dialog.svg)

## W znacznikach

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## W Pythonie

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Uruchamianie i odczytywanie odpowiedzi

`execute(app)` pokazuje okno dialogowe i odpowiada, gdy się zamknie. Procedura obsługi nigdy na nie nie czeka
(`await`): uruchamia zadanie, które czeka, inaczej pętla klatek się zakleszcza.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Odpowiedź zależy od rzędu przycisków; OK odpowiada tym, co zwraca `accept()`:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `title` | `""` | Podpis na górnej krawędzi. |
| `buttons` | `"ok-cancel"` | Rząd: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` lub `none`. |
| `prompt` | `""` | Wiersz tekstu nad przyciskami. |
| `modal_width`, `modal_height` | `50`, `10` | Rozmiar, o który prosi; okno jest wyśrodkowane. |
| `first_focus` | `None` | Kontrolka, do której klawiatura trafia najpierw. |
| `help_topic` | `""` | Co pokazuje F1, gdy klawiatura jest w tym oknie. |
| `closable` | `True` | Czy róg `[■]` jest rysowany i zamyka okno. |
| `close_on_outside_click` | `False` | Czy kliknięcie poza oknem je anuluje, tak jak Esc. |
| `buttons_row` | własny | Własne przyciski okna dialogowego, ostatnie w kolejności Tab; własne przyciski wylicza się przy `buttons: "none"`. |

| Odpowiedź | Wiersz |
|---|---|
| `accept()` / `None` | OK / Cancel lub Esc |
| `True` / `False` / `None` | Yes / No / Cancel lub Esc |

## Klawisze

| Klawisz | Co robi |
|---|---|
| Tab, Shift+Tab | Następna lub poprzednia kontrolka; przyciski okna dialogowego są na końcu |
| Alt+litera | Kontrolka, której podpis oznacza tę literę przez `~` |
| Enter | Przycisk domyślny (OK, Yes) |
| Esc | Anuluj: okno dialogowe odpowiada `None` |

## Zobacz też

- [`Dialog` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
