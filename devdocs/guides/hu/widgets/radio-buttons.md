<!-- source: 6d035ea79436 -->
# RadioButtons

Választások oszlopa, amelyek közül pontosan egy van kiválasztva: a Turbo Vision `TRadioButtons`-a. A `value` a
kiválasztott elem indexe. [Cluster](cluster.md), ahogyan a [CheckBoxes](check-boxes.md) is.

![Három választógomb egy párbeszédablakban, a második kiválasztva](../../en/widgets/shots/radio-buttons.svg)

## A jelölőnyelvben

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

## Pythonban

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

A választ indexként vagy feliratként olvassa ki:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `items` | `[]` | A feliratok, mindegyik egy opcionális `~A~` betűvel. |
| `value` | `0` | A kiválasztott elem indexe. |
| `sel` | `0` | Az elem, amelyen a billentyűzet áll; itt a mozgatása az elemet ki is választja. |
| `enable_mask` | `-1` | A kiválasztható elemek, mindegyik egy bittel; a törölt bit kiszürkíti az elemet. |
| `tooltips` | `[]` | Az egyes elemek tippje, az `items` sorrendjében. |
| `choice` | | A kiválasztott felirat `~` jel nélkül (csak olvasható). |

A `height`-nál több sor egy további oszlopban folytatódik.

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| Up, Down, Home, End | Mozgás, és a célelem kiválasztása |
| Left, Right | A következő oszlop, ha több van |
| Space | Kiválasztja az elemet |
| Alt+betű, betű | Kiválasztja azt az elemet, amelynek felirata azt a betűt jelöli |

Egy kattintás a mutató alatti elemet választja ki.

## Lásd még

- [`RadioButtons` a könyvtári referenciában](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
