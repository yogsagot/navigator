<!-- source: 36b89890519f -->
# MaskedField

Podpis i [MaskedLine](masked-line.md) obok siebie: cyfry w stałych miejscach i nic poza tym. Kształt
[Field](field.md), bez przycisku historii.

![Pole z maską w oknie dialogowym, zawierające godzinę](../../en/widgets/shots/masked-field.svg)

## W znacznikach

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

## W Pythonie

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

`value` sięga do wiersza wewnątrz (`field.entry.value`) w obie strony.

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `value` | `""` | Tekst w wierszu (alias `entry.value`). |
| `label_text` | `""` | Podpis z jednym fragmentem `~A~`. |
| `label_width` | `12` | Kolumny, które zajmuje podpis, zanim zacznie się wiersz. |
| `mask` | `""` | Kształt: `9` to miejsce na cyfrę, wszystko inne to stały znak. |
| `base` | `10` | Jakie cyfry przyjmuje miejsce, od `0` do `base - 1`. |
| `page_keys` | `True` | Czy PgUp i PgDn zmieniają wiersz o dziesięć, czy przekazują klawisz na zewnątrz. |
| `key` | `""` | Co pole edytuje, po nazwie, dla strony, która wypełnia i zbiera swoje pola. |

Jego części mają identyfikatory: `caption` (`Label`) i `entry` (`MaskedLine`).

## Klawisze

Alt+litera przenosi klawiaturę do wiersza; każdy inny klawisz należy do [MaskedLine](masked-line.md).

## Zobacz też

- [`MaskedField` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
