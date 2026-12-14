<!-- source: 5cc31465d886 -->
# ChoiceField

Un rètol, una [ChoiceLine](choice-line.md) i el botó `▐↓▌` que en desplega les opcions, en una sola fila: un
[Field](field.md) el valor del qual només pot ser un d'una llista fixa. Només marcatge, una `HorizontalLayout` de tres.

![Dos camps d'opció en un quadre de diàleg, propietari «root» i grup «staff»](../../en/widgets/shots/choice-field.svg)

## En marcatge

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

## En Python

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

`value` i `choices` són àlies dels de la línia i del botó, de manera que qui el crida no hi ha d'entrar mai:
`dialog.owner.value`. Un àlies arriba al seu destí només quan el camp ha construït els fills, així que assigneu-los
després de construir-lo, no com a arguments de paraula clau del constructor.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `label_text` | `""` | El rètol, amb una lletra `~A~` que posa el focus a la línia. |
| `label_width` | `12` | Les columnes que ocupa el rètol abans de la línia. |
| `value` | `""` | El text de la línia: una de les `choices`, o el valor amb què s'ha inicialitzat. |
| `choices` | `[]` | El que desplega el botó. |
| `key` | `""` | Què edita, per nom, per a una pàgina que inicialitza i recull els seus camps. |

Fa una fila d'alçada; no hi escriviu `height: 1`. Els fills són `caption`, `entry` i `history`.

## Tecles

Com les de [ChoiceLine](choice-line.md): totes les tecles excepte Tab, Shift+Tab, Esc, Up, Down i Alt+lletra
despleguen la llista, i una d'imprimible hi fa una cerca. Alt i la lletra del rètol porten el teclat a la línia.

## Vegeu també

- [`ChoiceField` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
