<!-- source: 5cc31465d886 -->
# ChoiceField

Un titlu, un [ChoiceLine](choice-line.md) și butonul `▐↓▌` care îi desfășoară alegerile, pe un singur rând: un [Field](field.md) a cărui valoare poate fi doar una dintr-o listă fixă. Numai marcaj, un `HorizontalLayout` din trei.

![Două câmpuri de alegere într-o casetă de dialog, proprietarul „root” și grupul „staff”](../../en/widgets/shots/choice-field.svg)

## În marcaj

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

## În Python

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

`value` și `choices` sunt aliasuri ale celor ale liniei și ale butonului, așa că cine îl apelează nu umblă niciodată înăuntru: `dialog.owner.value`. Un alias ajunge la ținta sa abia după ce câmpul și-a construit copiii, așa că setați-le după construire, nu ca argumente cu nume ale constructorului.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `label_text` | `""` | Titlul, cu o literă `~A~` care mută focusul pe linie. |
| `label_width` | `12` | Coloanele pe care le ocupă titlul înaintea liniei. |
| `value` | `""` | Textul din linie: unul dintre `choices` sau valoarea inițială primită. |
| `choices` | `[]` | Ce desfășoară butonul. |
| `key` | `""` | Ce editează, după nume, pentru o pagină care îi dă câmpurilor valori inițiale și le colectează. |

Are un rând înălțime; nu scrieți `height: 1` sub el. Copiii sunt `caption`, `entry` și `history`.

## Taste

Ca la [ChoiceLine](choice-line.md): orice tastă în afară de Tab, Shift+Tab, Esc, Up, Down și Alt+literă desfășoară lista, iar una tipăribilă caută în ea. Alt și litera titlului mută tastatura în linie.

## Vedeți și

- [`ChoiceField` în referința bibliotecii](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
