<!-- source: 36b89890519f -->
# MaskedField

Napis in [MaskedLine](masked-line.md) drug ob drugem: števke na stalnih mestih in nič drugega. Oblika
[Field](field.md), brez gumba zgodovine.

![Polje z masko v pogovornem oknu, ki vsebuje čas](../../en/widgets/shots/masked-field.svg)

## V oznakah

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

## V Pythonu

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

`value` seže do vrstice v notranjosti (`field.entry.value`) v obe smeri.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `value` | `""` | Besedilo v vrstici (vzdevek za `entry.value`). |
| `label_text` | `""` | Napis z enim odsekom `~A~`. |
| `label_width` | `12` | Stolpci, ki jih zavzame napis, preden se začne vrstica. |
| `mask` | `""` | Oblika: `9` je mesto za števko, vse drugo je dobesedni znak. |
| `base` | `10` | Katere števke sprejme mesto, od `0` do `base - 1`. |
| `page_keys` | `True` | Ali PgUp in PgDn premakneta vrstico za deset ali se podata navzven. |
| `key` | `""` | Kaj polje ureja, po imenu, za stran, ki svojim poljem da začetne vrednosti in jih pobere. |

Njegovi deli imajo id-je: `caption` (`Label`) in `entry` (`MaskedLine`).

## Tipke

Alt+črka postavi tipkovnico v vrstico; vse druge tipke so tipke [MaskedLine](masked-line.md).

## Glejte tudi

- [`MaskedField` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
