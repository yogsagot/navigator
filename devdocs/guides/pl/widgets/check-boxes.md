<!-- source: ab11515117ab -->
# CheckBoxes

Kolumna niezależnych pól do włączania i wyłączania: `TCheckBoxes` z Turbo Vision. Jego `value` to jedna liczba, po
bicie na element, więc trzy pola zaznaczone na pierwszej i ostatniej pozycji dają `0b101`. To [Cluster](cluster.md),
tak jak [RadioButtons](radio-buttons.md).

![Trzy pola wyboru w oknie dialogowym, pierwsze i ostatnie zaznaczone, środkowe w stanie mieszanym](../../en/widgets/shots/check-boxes.svg)

## W znacznikach

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Początkowe zaznaczenia ustawia się z Pythona, jako liczbę: `dialog.options.value = 0b101`.

## W Pythonie

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Odczytuje się je według bitu albo według podpisu:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` pokazuje pole jako `[?]`, ani włączone, ani wyłączone: jedno okno dialogowe nad kilkoma rzeczami, które się
różnią. Taki bit jest w `value` wyłączony. Naciśnięcie go włącza; bit w `tristate` może wrócić z powrotem do `[?]`.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `items` | `[]` | Podpisy, każdy z opcjonalną literą `~A~`. |
| `value` | `0` | Zaznaczone pola, bit *i* dla elementu *i*. |
| `mixed` | `0` | Pola pokazywane jako `[?]`. |
| `tristate` | `0` | Pola, które naciśnięcie może przywrócić do `[?]`. |
| `sel` | `0` | Element, na którym jest klawiatura; przesunięcie go niczego nie zaznacza. |
| `enable_mask` | `-1` | Elementy, które można zmieniać, po bicie na każdy; wyzerowany bit wyszarza element. |
| `tooltips` | `[]` | Podpowiedź (tooltip) każdego elementu, równolegle z `items`. |
| `checked` | | Zaznaczone podpisy bez znaków `~` (tylko do odczytu). |

Wiersze, które nie mieszczą się w `height`, przechodzą do kolejnej kolumny. Znaczniki pól idą za opcją aplikacji
`--marks` (`[X]`, `[■]`...) albo za właściwością stylu `look`.

## Klawisze

| Klawisz | Co robi |
|---|---|
| Up, Down, Home, End | Przechodzi między elementami |
| Left, Right | Następna kolumna, gdy jest ich kilka |
| Space | Zaznacza element lub usuwa zaznaczenie |
| Alt+litera, litera | Zaznacza lub odznacza element, którego podpis ją wyróżnia |

Kliknięcie zaznacza element pod wskaźnikiem.

## Zobacz też

- [`CheckBoxes` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
