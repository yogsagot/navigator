<!-- source: 9a294b3f4fbf -->
# DateField

Un rótulo, unha liña que contén unha data e o botón `▐↓▌` que desprega un calendario para escoller unha nel: un
[Field](field.md) cuxo botón de historial é un [DateButton](date-button.md). A liña é unha
[MaskedLine](masked-line.md) con díxitos nos lugares que lles dá `date_format`.

![Un campo de data que contén 15-03-2026 nunha caixa de diálogo](../../en/widgets/shots/date-field.svg)

## En marcado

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

A diferenza dun [Field](field.md), un `DateField` non ten altura propia: escriba `height: 1`. `value` é o texto da
liña, escrito como o escribe `date_format`. Inicialíceo desde Python (`dialog.due.value = "15-03-2026"`) e léao do
mesmo xeito; `datetime.datetime.strptime(value, format)` convérteo nunha data.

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

| Propiedade | Por defecto | Que é |
|---|---|---|
| `label_text` | `""` | O rótulo, cun tramo `~A~`. |
| `label_width` | `12` | Cantas columnas ocupa o rótulo antes de que comece a liña. |
| `date_format` | `"%d-%m-%Y"` | Como escribe a liña unha data, coas directivas de `strftime`. |
| `value` | `""` | O texto da liña (un alias do `value` da súa `MaskedLine`). |

Os seus fillos teñen ids: `caption` (o [Label](label.md)), `entry` (a [MaskedLine](masked-line.md)) e `picker` (o
[DateButton](date-button.md)).

## Teclas

| Tecla | Que fai |
|---|---|
| díxitos | Tecléanse sobre os lugares que lles dá o formato |
| Up, Down | Avanzan ou retroceden a data segundo o lugar baixo o cursor de texto: un día ou dez, un mes ou dez, un ano ata mil |
| Alt+Down | Desprega o calendario |
| Alt+letra | A letra marcada do rótulo pon o foco na liña |

Ao avanzar ou retroceder lévase como fai un calendario: `31-10-2026` máis un día é `01-11-2026`.

## Vexa tamén

- [`DateField` na referencia da biblioteca](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
