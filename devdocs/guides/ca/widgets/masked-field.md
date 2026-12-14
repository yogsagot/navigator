<!-- source: 36b89890519f -->
# MaskedField

Un rètol i una [MaskedLine](masked-line.md) l'un al costat de l'altra: dígits en posicions fixes, i res més. La forma
d'un [Field](field.md), sense el botó d'historial.

![Un camp amb màscara en un diàleg que conté una hora](../../en/widgets/shots/masked-field.svg)

## En marcatge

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

`value` arriba a la línia de dins (`field.entry.value`) en tots dos sentits.

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `value` | `""` | El text de la línia (un àlies d'`entry.value`). |
| `label_text` | `""` | El rètol, amb un sol tram `~A~`. |
| `label_width` | `12` | Les columnes que ocupa el rètol abans que comenci la línia. |
| `mask` | `""` | La forma: `9` és la posició d'un dígit, qualsevol altra cosa és un literal. |
| `base` | `10` | Quins dígits accepta una posició, de `0` a `base - 1`. |
| `page_keys` | `True` | Si PgUp i PgDn fan avançar la línia de deu en deu, o passen cap enfora. |
| `key` | `""` | Què edita el camp, pel nom, per a una pàgina que inicialitza i recull els seus camps. |

Les seves parts tenen identificadors: `caption` (el `Label`) i `entry` (la `MaskedLine`).

## Tecles

Alt+lletra posa el teclat a la línia; totes les altres tecles són les de la [MaskedLine](masked-line.md).

## Vegeu també

- [`MaskedField` a la referència de la biblioteca](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md)
