<!-- source: 36b89890519f -->
# MaskedField

Een opschrift en een [MaskedLine](masked-line.md) naast elkaar: cijfers op vaste plaatsen, en verder niets. De vorm
van [Field](field.md), zonder de geschiedenisknop.

![Een gemaskeerd veld in een dialoogvenster met een tijd](../../en/widgets/shots/masked-field.svg)

## In opmaak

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

`value` bereikt de regel binnenin (`field.entry.value`) in beide richtingen.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `value` | `""` | De tekst in de regel (een alias van `entry.value`). |
| `label_text` | `""` | Het opschrift, met één `~A~`-reeks. |
| `label_width` | `12` | De kolommen die het opschrift inneemt voordat de regel begint. |
| `mask` | `""` | De vorm: `9` is de plaats van een cijfer, al het andere letterlijke tekst. |
| `base` | `10` | Welke cijfers een plaats aanneemt, `0` tot `base - 1`. |
| `page_keys` | `True` | Of PgUp en PgDn de regel met tien verzetten, of naar buiten doorgeven. |
| `key` | `""` | Wat het veld bewerkt, bij naam, voor een pagina die haar velden vult en uitleest. |

Zijn delen hebben id's: `caption` (het `Label`) en `entry` (de `MaskedLine`).

## Toetsen

Alt+letter zet het toetsenbord in de regel; elke andere toets is die van de [MaskedLine](masked-line.md).

## Zie ook

- [`MaskedField` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md)
