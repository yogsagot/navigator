<!-- source: 6d035ea79436 -->
# RadioButtons

Pasirinkimų stulpelis, kuriame pasirinktas lygiai vienas: Turbo Vision `TRadioButtons`. Jo `value` yra pasirinktojo
indeksas. Tai [Cluster](cluster.md), kaip ir [CheckBoxes](check-boxes.md).

![Trys perjungikliai dialogo lange, pasirinktas antrasis](../../en/widgets/shots/radio-buttons.svg)

## Žymėjime

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python kalba

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Atsakymą nuskaitykite kaip indeksą arba kaip jo antraštę:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `items` | `[]` | Antraštės, kiekviena su neprivaloma raide `~A~`. |
| `value` | `0` | Pasirinkto elemento indeksas. |
| `sel` | `0` | Elementas, ant kurio yra klaviatūra; čia jį perkeliant elementas kartu ir pasirenkamas. |
| `enable_mask` | `-1` | Elementai, kuriuos galima pasirinkti, po bitą kiekvienam; išvalytas bitas elementą papilkina. |
| `tooltips` | `[]` | Kiekvieno elemento patarimas, ta pačia tvarka kaip `items`. |
| `choice` | | Pasirinkta antraštė be žymės `~` (tik skaityti). |

Eilutės, netelpančios į `height`, tęsiamos kitame stulpelyje.

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| Up, Down, Home, End | Juda ir pasirenka elementą, į kurį perėjo |
| Left, Right | Kitas stulpelis, kai jų yra keli |
| Space | Pasirenka elementą |
| Alt+raidė, raidė | Pasirenka elementą, kurio antraštė ją pažymi |

Spustelėjimas pasirenka elementą po pelės žymekliu.

## Taip pat žr.

- [`RadioButtons` bibliotekos žinyne](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
