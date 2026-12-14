<!-- source: 36b89890519f -->
# MaskedField

Una didascalia e un [MaskedLine](masked-line.md) affiancati: cifre in posizioni fisse, e nient'altro. La forma di
[Field](field.md), senza il pulsante della cronologia.

![Un campo con maschera in una finestra di dialogo, che contiene un orario](../../en/widgets/shots/masked-field.svg)

## Nel markup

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

## In Python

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

`value` raggiunge la riga interna (`field.entry.value`) in entrambe le direzioni.

## Proprietà

| Proprietà | Predefinito | Che cos'è |
|---|---|---|
| `value` | `""` | Il testo nella riga (un alias di `entry.value`). |
| `label_text` | `""` | La didascalia, con un solo tratto `~A~`. |
| `label_width` | `12` | Le colonne che la didascalia occupa prima che cominci la riga. |
| `mask` | `""` | La forma: `9` è il posto di una cifra, qualsiasi altra cosa un carattere letterale. |
| `base` | `10` | Quali cifre accetta un posto, da `0` a `base - 1`. |
| `page_keys` | `True` | Se PgUp e PgDn fanno avanzare la riga di dieci, o passano il tasto verso l'esterno. |
| `key` | `""` | Ciò che il campo modifica, per nome, per una pagina che riempie e raccoglie i suoi campi. |

Le sue parti hanno degli id: `caption` (il `Label`) ed `entry` (il `MaskedLine`).

## Tasti

Alt+lettera porta la tastiera nella riga; ogni altro tasto è quello del [MaskedLine](masked-line.md).

## Vedi anche

- [`MaskedField` nel riferimento della libreria](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Finestre di dialogo e controlli](../09-dialogs-and-controls.md)
