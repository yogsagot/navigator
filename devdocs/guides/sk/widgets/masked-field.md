<!-- source: 36b89890519f -->
# MaskedField

Popis a [MaskedLine](masked-line.md) vedľa seba: číslice na pevných miestach a nič iné. Tvar [Field](field.md), bez
tlačidla histórie.

![Pole s maskou v dialógovom okne, ktoré obsahuje čas](../../en/widgets/shots/masked-field.svg)

## V značkovaní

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

## V Pythone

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

`value` siaha na riadok vo vnútri (`field.entry.value`) oboma smermi.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `value` | `""` | Text v riadku (alias pre `entry.value`). |
| `label_text` | `""` | Popis s jedným úsekom `~A~`. |
| `label_width` | `12` | Stĺpce, ktoré zaberie popis, kým začne riadok. |
| `mask` | `""` | Tvar: `9` je miesto pre číslicu, čokoľvek iné je doslovný znak. |
| `base` | `10` | Ktoré číslice miesto prijme, `0` až `base - 1`. |
| `page_keys` | `True` | Či PgUp a PgDn posunú riadok o desať, alebo sa odovzdajú ďalej von. |
| `key` | `""` | Čo pole upravuje, podľa názvu, pre stránku, ktorá svoje polia naplní a zozbiera. |

Jeho časti majú identifikátory: `caption` (`Label`) a `entry` (`MaskedLine`).

## Klávesy

Alt+písmeno presunie klávesnicu do riadka; všetky ostatné klávesy patria [MaskedLine](masked-line.md).

## Pozri tiež

- [`MaskedField` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
