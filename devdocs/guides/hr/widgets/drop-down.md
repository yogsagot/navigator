<!-- source: ea6e78e6edaf -->
# DropDown

Okvir koji gumb spušta preko retka dijaloškog okvira: uokviren, baca sjenu, položen preko dijaloškog okvira kao
modalni prozor i ponovno uklonjen tipkom Esc, izborom ili klikom izvan njega. To nije widget koji postavljate, nego
osnova koju dijele tri padajuća popisa knjižnice -- [HistoryList](history-list.md) (popis), `Calendar` gumba
[DateButton](date-button.md) (mjesec) i `TimePicker` gumba [TimeButton](time-button.md) (brojčanik sata) -- i osnova
vašeg vlastitog.

![Polje izbora s popisom korisnika spuštenim preko dijaloškog okvira](../../en/widgets/shots/drop-down.svg)

## U označavanju

Padajući popis nikad se ne deklarira: deklarira se gumb koji ga spušta. Ovdje `▐↓▌` polja
[ChoiceField](choice-field.md) spušta `HistoryList` njegovih `choices`:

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

## U Pythonu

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

`dialog.owner.entry.drop()` spušta ga iz koda, kao što to čini tipka ili klik na redak.

## Vlastiti padajući popis

Umiješajte `DropDown` iza pogleda kojim jest, postavite ga metodom `pin_rect` u koordinatama zaslona i predajte ga
metodi `overlay` aplikacije. `close()` ga uklanja:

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

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `close_on_outside_click` | `True` | Zatvara li ga klik izvan njega, kao što to čini Esc. |
| `shadow` | `True` | Baca sjenu prozora (atribut klase). |

Modalan je od početka: tipkovnica ostaje u njemu dok se ne zatvori.

## Tipke

| Tipka | Što radi |
|---|---|
| Esc | Zatvara ga, ne birajući ništa |
| Enter, dvoklik | Bira (vlastita metoda `choose()` pogleda) |

Vlastite tipke pogleda imaju prednost: `HistoryList` se pomiče strelicama i pretražuje dok tipkate.

## Vidi također

- [`DropDown` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
