<!-- source: 36b89890519f -->
# MaskedField

Un titlu și un [MaskedLine](masked-line.md) unul lângă altul: cifre în locuri fixe și nimic altceva. Forma lui
[Field](field.md), fără butonul de istoric.

![Un câmp cu mască într-o casetă de dialog, care conține o oră](../../en/widgets/shots/masked-field.svg)

## În marcaj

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

## În Python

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

`value` ajunge la linia din interior (`field.entry.value`) în ambele sensuri.

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `value` | `""` | Textul din linie (un alias pentru `entry.value`). |
| `label_text` | `""` | Titlul, cu o singură secvență `~A~`. |
| `label_width` | `12` | Coloanele pe care le ocupă titlul înainte de începutul liniei. |
| `mask` | `""` | Forma: `9` este locul unei cifre, orice altceva este un caracter literal. |
| `base` | `10` | Ce cifre acceptă un loc, de la `0` la `base - 1`. |
| `page_keys` | `True` | Dacă PgUp și PgDn schimbă linia cu câte zece sau trec tasta mai departe, în afară. |
| `key` | `""` | Ce editează câmpul, după nume, pentru o pagină care dă valori inițiale câmpurilor sale și le colectează. |

Părțile sale au id-uri: `caption` (`Label`) și `entry` (`MaskedLine`).

## Taste

Alt+literă mută tastatura în linie; toate celelalte taste sunt ale lui [MaskedLine](masked-line.md).

## Vedeți și

- [`MaskedField` în referința bibliotecii](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
