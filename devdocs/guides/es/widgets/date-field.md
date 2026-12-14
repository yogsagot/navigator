<!-- source: 9a294b3f4fbf -->
# DateField

Un título, una línea que contiene una fecha y el botón `▐↓▌` que despliega un calendario para elegirla: un
[Field](field.md) cuyo botón de historial es un [DateButton](date-button.md). La línea es un
[MaskedLine](masked-line.md) con dígitos en los lugares que les da `date_format`.

![Un campo de fecha con 15-03-2026 en un cuadro de diálogo](../../en/widgets/shots/date-field.svg)

## En el marcado

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

A diferencia de un [Field](field.md), un `DateField` no tiene altura propia: escriba `height: 1`. `value` es el texto
de la línea, escrito como lo escribe `date_format`. Se inicializa desde Python (`dialog.due.value = "15-03-2026"`)
y se lee de la misma manera; `datetime.datetime.strptime(value, format)` lo convierte en una fecha.

## En Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Propiedades

| Propiedad | Predeterminado | Qué es |
|---|---|---|
| `label_text` | `""` | El título, con un tramo `~A~`. |
| `label_width` | `12` | Cuántas columnas ocupa el título antes de que empiece la línea. |
| `date_format` | `"%d-%m-%Y"` | Cómo escribe la línea una fecha, con las directivas de `strftime`. |
| `value` | `""` | El texto de la línea (un alias del `value` de su `MaskedLine`). |

Sus hijos tienen id: `caption` (el [Label](label.md)), `entry` (el [MaskedLine](masked-line.md)) y `picker`
(el [DateButton](date-button.md)).

## Teclas

| Tecla | Qué hace |
|---|---|
| dígitos | Se escriben sobre los lugares que les da el formato |
| Up, Down | Cambian la fecha según el lugar bajo el cursor de texto: un día o diez, un mes o diez, un año hasta mil |
| Alt+Down | Despliega el calendario |
| Alt+letra | La letra marcada del título lleva el foco a la línea |

El cambio se arrastra como en un calendario: `31-10-2026` más un día es `01-11-2026`.

## Véase también

- [`DateField` en la referencia de la biblioteca](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Cuadros de diálogo y controles](../09-dialogs-and-controls.md)
