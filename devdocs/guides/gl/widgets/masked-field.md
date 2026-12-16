<!-- source: 36b89890519f -->
# MaskedField

Un rótulo e unha [MaskedLine](masked-line.md) un ao lado da outra: díxitos en lugares fixos, e nada máis. A forma
dun [Field](field.md), sen o botón de historial.

![Un campo con máscara nunha caixa de diálogo que contén unha hora](../../en/widgets/shots/masked-field.svg)

## En marcado

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## En Python

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` chega á liña de dentro (`field.entry.value`) nos dous sentidos.

## Propiedades

| Propiedade | Por defecto | Que é |
|---|---|---|
| `value` | `""` | O texto da liña (un alias de `entry.value`). |
| `label_text` | `""` | O rótulo, cun tramo `~A~`. |
| `label_width` | `12` | As columnas que ocupa o rótulo antes de que comece a liña. |
| `mask` | `""` | A forma: `9` é o lugar dun díxito, calquera outra cousa un literal. |
| `base` | `10` | Que díxitos admite un lugar, de `0` a `base - 1`. |
| `page_keys` | `True` | Se PgUp e PgDn avanzan ou retroceden a liña de dez en dez, ou pasan cara a fóra. |
| `key` | `""` | O que edita o campo, por nome, para unha páxina que inicializa e recolle os seus campos. |

As súas partes teñen ids: `caption` (o `Label`) e `entry` (a `MaskedLine`).

## Teclas

Alt+letra pon o teclado na liña; todas as demais teclas son as da [MaskedLine](masked-line.md).

## Vexa tamén

- [`MaskedField` na referencia da biblioteca](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Caixas de diálogo e controis](../09-dialogs-and-controls.md)
