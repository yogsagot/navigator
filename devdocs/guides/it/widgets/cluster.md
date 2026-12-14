<!-- source: 312ba75240ee -->
# Cluster

Ciò che una colonna di [caselle di controllo](check-boxes.md) e una colonna di [pulsanti di opzione](radio-buttons.md)
hanno in comune, il `TCluster` di Turbo Vision: un [Control](control.md) che disegna da sé le proprie voci, ciascuna una
didascalia con un segno davanti, si sposta tra di esse con le frecce e risponde alla lettera di ogni voce. Creane una
sottoclasse per una scelta con una regola propria; ciò che mostra il segno di una voce e ciò che Space le fa sono
tutta la differenza della sottoclasse.

![Una finestra di dialogo in cui si possono scegliere due condimenti su cinque; con due scelti, gli altri sono in grigio](../../en/widgets/shots/cluster.svg)

## Nel markup

Una sottoclasse scritta in Python si mette nel markup come i cluster della libreria, con gli `items` tradotti come i
loro:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Two of five, the cluster on this page's Python half standing in as CheckBoxes.
Toppings(Dialog):
    modal_width: 34
    modal_height: 12
    title: "Pizza"
    buttons: "ok"

    CheckBoxes:
        id: picks
        x: 3
        y: 2
        width: 28
        height: 5
        items: ["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"]
        value: 0b00101
```

Importa la tua classe al suo posto (`from myapp.picks import Picks`) una volta che sta in un modulo tutto suo.

## In Python

<!-- shot: 40x14 -->
```python
from navkit.reactive import reactive
from navml.widgets.dialog.cluster import Cluster
from navml.widgets.dialog.dialog import Dialog


class Picks(Cluster):
    """Check boxes that allow at most `limit` ticks: the rest grey out once that many are."""

    limit: int = reactive(2)

    def chosen(self, index: int) -> bool:
        return bool(self.value >> index & 1)

    def count(self) -> int:
        return bin(self.value).count("1")

    def item_enabled(self, index: int) -> bool:
        return super().item_enabled(index) and (self.chosen(index) or self.count() < self.limit)

    def toggle(self, index: int) -> None:
        self.value ^= 1 << index


def example() -> Dialog:
    dialog = Dialog(title="Pizza", buttons="ok", modal_width=34, modal_height=12)
    Picks(parent=dialog, x=3, y=2, width=28, height=5, limit=2, value=0b00101,
          items=["~C~heese", "~H~am", "~M~ushrooms", "~O~lives", "~P~ineapple"])
    return dialog
```

Il resto lo fa la base: le frecce saltano una voce in grigio, un clic o una lettera non la prendono, e i segni vengono
dall'aspetto dell'applicazione (`[X]`, `(•)` o riquadri). Un cluster più basso delle sue voci continua in una seconda
colonna.

Un selettore di tipo trova le corrispondenze per nome di classe lungo tutta la gerarchia, quindi `Cluster::item:disabled`
mette già in grigio le voci che non può prendere; i suoi colori li dà lui stesso, qui con i colori dei cluster della
finestra di dialogo:

```nss
Picks                   { fg: $dialog-cluster-normal-fg; bg: $dialog-cluster-normal-bg }
Picks::item:selected    { fg: $dialog-cluster-selected-fg; bg: $dialog-cluster-selected-bg }
Picks::shortcut         { fg: $dialog-cluster-shortcut-fg }
```

Se invece crei una sottoclasse di `CheckBoxes`, ne erediti anche l'aspetto.

## Che cosa ridefinisce una sottoclasse

| Metodo | La risposta della base | Che cosa decide |
|---|---|---|
| `chosen(index)` | `False` | Se la voce è attiva. |
| `toggle(index)` | nulla | Che cosa fanno Space, un clic o la lettera della voce. |
| `mark_index(index)` | `1` se scelta, altrimenti `0` | Quale dei cinque segni mostra: `[ ]`, `[X]`, `[?]`, `( )`, `(•)`. |
| `mark_states(index)` | `{"checked": chosen}` | Gli stati con cui si dà lo stile alla parte `::mark`. |
| `item_enabled(index)` | il suo bit di `enable_mask` | Se può essere scelta. |

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `items` | `[]` | Le didascalie, ciascuna con una `~lettera~` facoltativa. |
| `value` | `0` | Ciò che è scelto; il suo significato lo decide la sottoclasse (un bit per voce, un indice). |
| `sel` | `0` | La voce su cui si trova la tastiera. Spostarla non significa scegliere. |
| `enable_mask` | `-1` | Un bit per voce: un bit azzerato la mette in grigio. |
| `tooltips` | `[]` | Uno per voce, al passo con `items`; `""` ricade sul `tooltip` del cluster. |
| `look` (stile) | `auto` | I segni: `auto` segue l'applicazione, oppure un insieme per nome. |

Parti: `::item`, `::mark` e `::shortcut`, con `:selected` (la voce della tastiera mentre ha il focus) e `:disabled`.
Tasti: Up/Down spostano, Left/Right spostano di una colonna, Home/End, Space cambia lo stato.

## Vedi anche

- [`Cluster` nel riferimento della libreria](../../../reference/navml/widgets/dialog/cluster/cluster.md#cluster)
- [CheckBoxes](check-boxes.md) e [RadioButtons](radio-buttons.md), i due della libreria
- [Control](control.md), la sua base
