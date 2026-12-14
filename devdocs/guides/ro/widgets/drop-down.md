<!-- source: ea6e78e6edaf -->
# DropDown

Caseta pe care un buton o desfășoară peste linia unei casete de dialog: încadrată, cu umbră, pusă peste caseta de
dialog ca fereastră modală și închisă din nou cu Esc, printr-o alegere sau printr-un clic în afara ei. Nu este un widget
pe care îl plasați, ci baza comună celor trei liste derulante ale bibliotecii -- [HistoryList](history-list.md) (o
listă), `Calendar` al lui [DateButton](date-button.md) (o lună) și `TimePicker` al lui [TimeButton](time-button.md) (un
cadran de ceas) -- și baza uneia proprii.

![Un câmp de alegere cu lista sa de utilizatori desfășurată peste caseta de dialog](../../en/widgets/shots/drop-down.svg)

## În marcaj

O listă derulantă nu se declară niciodată: se declară butonul care o desfășoară. Aici butonul `▐↓▌` al unui
[ChoiceField](choice-field.md) desfășoară un `HistoryList` cu valorile sale `choices`:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## În Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` o desfășoară din cod, așa cum o face o tastă sau un clic pe linie.

## O listă derulantă proprie

Adăugați `DropDown` ca mixin după clasa vederii care este, plasați-o cu `pin_rect` în coordonate de ecran și dați-o
metodei `overlay` a aplicației. `close()` o închide:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `close_on_outside_click` | `True` | Dacă un clic în afara ei o închide, așa cum face Esc. |
| `shadow` | `True` | Aruncă umbra unei ferestre (un atribut de clasă). |

Este modală de la început: tastatura rămâne în ea până se închide.

## Taste

| Tastă | Ce face |
|---|---|
| Esc | O închide fără a alege nimic |
| Enter, dublu clic | Alege (metoda `choose()` proprie vederii) |

Tastele proprii ale vederii au întâietate: un `HistoryList` se mută cu săgețile și caută pe măsură ce tastați.

## Vedeți și

- [`DropDown` în referința bibliotecii](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
