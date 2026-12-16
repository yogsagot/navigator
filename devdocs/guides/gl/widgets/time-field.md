<!-- source: 2238d4e7a151 -->
# TimeField

Un rótulo, unha liña que contén unha hora e o botón `▐↓▌` que desprega unha esfera do reloxo na que escoller unha: un
[Field](field.md) cuxo botón de historial é un [TimeButton](time-button.md). A liña é unha
[MaskedLine](masked-line.md) con díxitos nos lugares que lles dá `time_format`.

![Un campo de hora con 09:30:00 nunha caixa de diálogo](../../en/widgets/shots/time-field.svg)

## En marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Igual que un [DateField](date-field.md), un `TimeField` non ten altura propia: escriba `height: 1`. `value` é o texto
da liña na grafía de `time_format`; asígneo unha vez construído o campo.

Un formato de 12 horas (`%I:%M %p`) lese e escríbese con `am`/`pm`; un formato sen `%S` deixa os segundos fóra da
esfera tamén.

## En Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `label_text` | `""` | O rótulo, cunha secuencia `~A~`. |
| `label_width` | `12` | Cantas columnas ocupa o rótulo antes de que comece a liña. |
| `time_format` | `"%H:%M:%S"` | Como escribe a liña unha hora, coas directivas de `strftime`. |
| `value` | `""` | O texto da liña (un alias do `value` da súa `MaskedLine`). |

Os seus fillos teñen ids: `caption` (o [Label](label.md)), `entry` (a [MaskedLine](masked-line.md)) e `picker`
(o [TimeButton](time-button.md)).

## Teclas

| Tecla | Que fai |
|---|---|
| díxitos | Escríbense sobre os lugares que lles dá o formato |
| Up, Down | Avanzar ou retroceder a hora no lugar baixo o cursor de texto, dando a volta ao día |
| Alt+Down | Despregar a esfera do reloxo |
| Alt+letra | A letra marcada do rótulo dálle o foco á liña |

Ao avanzar lévase coma nun reloxo: `23:59:30` máis un minuto é `00:00:30`.

## Vexa tamén

- [`TimeField` na referencia da biblioteca](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
