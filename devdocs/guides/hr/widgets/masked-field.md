<!-- source: 36b89890519f -->
# MaskedField

Natpis i [MaskedLine](masked-line.md) jedan pokraj drugoga: znamenke na stalnim mjestima i ništa drugo. Oblik widgeta [Field](field.md), bez gumba povijesti.

![Maskirano polje u dijaloškom okviru s vremenom](../../en/widgets/shots/masked-field.svg)

## U označavanju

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

## U Pythonu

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

`value` u oba smjera dopire do retka unutra (`field.entry.value`).

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `value` | `""` | Tekst u retku (alias od `entry.value`). |
| `label_text` | `""` | Natpis, s jednim nizom `~A~`. |
| `label_width` | `12` | Stupci koje natpis zauzima prije nego što redak počne. |
| `mask` | `""` | Oblik: `9` je mjesto znamenke, sve ostalo doslovni znak. |
| `base` | `10` | Koje znamenke mjesto prima, od `0` do `base - 1`. |
| `page_keys` | `True` | Mijenjaju li PgUp i PgDn redak za korak od deset ili se prosljeđuju prema van. |
| `key` | `""` | Što polje uređuje, po imenu, za stranicu koja svojim poljima zadaje početne vrijednosti i skuplja ih. |

Njegovi dijelovi imaju id-ove: `caption` (`Label`) i `entry` (`MaskedLine`).

## Tipke

Alt+slovo stavlja tipkovnicu u redak; sve ostale tipke pripadaju widgetu [MaskedLine](masked-line.md).

## Vidi također

- [`MaskedField` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
