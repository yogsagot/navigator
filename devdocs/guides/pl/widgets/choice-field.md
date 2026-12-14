<!-- source: 5cc31465d886 -->
# ChoiceField

Podpis, [ChoiceLine](choice-line.md) i przycisk `▐↓▌`, który rozwija jego możliwości wyboru, w jednym wierszu:
[Field](field.md), którego wartość może być tylko jedną z ustalonej listy. Same znaczniki, `HorizontalLayout` z trzech
elementów.

![Dwa pola wyboru z listy w oknie dialogowym, właściciel „root” i grupa „staff”](../../en/widgets/shots/choice-field.svg)

## W znacznikach

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## W Pythonie

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` i `choices` to aliasy właściwości wiersza i przycisku, więc wywołujący nigdy nie sięga do środka:
`dialog.owner.value`. Alias dociera do celu dopiero wtedy, gdy pole zbuduje swoje dzieci, więc należy je ustawiać po
utworzeniu pola, a nie jako argumenty nazwane konstruktora.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `label_text` | `""` | Podpis z jedną literą `~A~`, która przenosi fokus do wiersza. |
| `label_width` | `12` | Liczba kolumn, które podpis zajmuje przed wierszem. |
| `value` | `""` | Tekst w wierszu: jedna z `choices` albo to, czym go zainicjowano. |
| `choices` | `[]` | To, co rozwija przycisk. |
| `key` | `""` | Co edytuje, po nazwie, dla strony, która inicjuje i zbiera swoje pola. |

Ma jeden wiersz wysokości; nie należy pisać pod nim `height: 1`. Jego dzieci to `caption`, `entry` i `history`.

## Klawisze

Jak w [ChoiceLine](choice-line.md): każdy klawisz poza Tab, Shift+Tab, Esc, Up, Down i Alt+litera rozwija listę,
a klawisz drukowalny ją przeszukuje. Alt z literą podpisu przenosi klawiaturę do wiersza.

## Zobacz też

- [`ChoiceField` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
