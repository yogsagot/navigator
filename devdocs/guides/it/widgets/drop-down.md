<!-- source: ea6e78e6edaf -->
# DropDown

Il riquadro che un pulsante fa scendere sopra la riga di una finestra di dialogo: con cornice, con ombra, sovrapposto
alla finestra di dialogo come finestra modale, e chiuso di nuovo con Esc, con una scelta o con un clic al di fuori. Non
è un widget da collocare, ma la base comune ai tre elenchi a discesa della libreria --
[HistoryList](history-list.md) (un elenco), il `Calendar` del [DateButton](date-button.md) (un mese) e il
`TimePicker` del [TimeButton](time-button.md) (un quadrante di orologio) -- e la base di uno tuo.

![Un ChoiceField con il suo elenco di utenti aperto sopra la finestra di dialogo](../../en/widgets/shots/drop-down.svg)

## Nel markup

Un elenco a discesa non si dichiara mai: si dichiara il pulsante che lo apre. Qui il `▐↓▌` di un
[ChoiceField](choice-field.md) apre un `HistoryList` delle sue `choices`:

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

## In Python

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

`dialog.owner.entry.drop()` lo apre da codice, come fanno un tasto o un clic sulla riga.

## Un elenco a discesa tuo

Aggiungi `DropDown` come mixin dopo la vista che rappresenta, posizionalo con `pin_rect` in coordinate dello schermo
e passalo a `overlay` dell'applicazione. `close()` lo chiude:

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

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `close_on_outside_click` | `True` | Se un clic all'esterno lo chiude, come fa Esc. |
| `shadow` | `True` | Proietta l'ombra di una finestra (un attributo di classe). |

È modale fin dall'inizio: la tastiera resta in esso finché non si chiude.

## Tasti

| Tasto | Cosa fa |
|---|---|
| Esc | Lo chiude senza scegliere nulla |
| Enter, doppio clic | Sceglie (il `choose()` della vista stessa) |

I tasti propri della vista vengono prima: un `HistoryList` si sposta con le frecce e cerca mentre digiti.

## Vedi anche

- [`DropDown` nel riferimento della libreria](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
