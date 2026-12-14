<!-- source: 5cc31465d886 -->
# ChoiceField

Un título, una [ChoiceLine](choice-line.md) y el botón `▐↓▌` que despliega sus opciones, en una sola fila: un [Field](field.md) cuyo valor solo puede ser uno de una lista fija. Solo marcado: un `HorizontalLayout` de tres.

![Dos campos de selección en un cuadro de diálogo, propietario "root" y grupo "staff"](../../en/widgets/shots/choice-field.svg)

## En el marcado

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

`value` y `choices` son alias de los de la línea y del botón, de modo que quien llama nunca tiene que entrar en ellos: `dialog.owner.value`. Un alias llega a su destino solo cuando el campo ha construido sus hijos, así que se asignan después de construirlo, no como argumentos del constructor.

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `label_text` | `""` | El título, con una letra `~A~` que da el foco a la línea. |
| `label_width` | `12` | Las columnas que ocupa el título delante de la línea. |
| `value` | `""` | El texto de la línea: uno de `choices`, o aquel con el que se inicializó. |
| `choices` | `[]` | Lo que despliega el botón. |
| `key` | `""` | Lo que edita, por nombre, para una página que inicializa y recoge sus campos. |

Ocupa una fila de alto; no se escribe `height: 1` debajo. Los hijos son `caption`, `entry` y `history`.

## Teclas

Las de [ChoiceLine](choice-line.md): toda tecla salvo Tab, Shift+Tab, Esc, Up, Down y Alt+letra despliega la lista, y una imprimible busca en ella. Alt y la letra del título llevan el teclado a la línea.

## Véase también

- [`ChoiceField` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
