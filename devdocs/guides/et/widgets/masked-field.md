<!-- source: 36b89890519f -->
# MaskedField

Pealdis ja [MaskedLine](masked-line.md) kõrvuti: numbrid kindlatel kohtadel ja mitte midagi muud. Vidina
[Field](field.md) kuju, ilma ajaloo nuputa.

![Maskiga väli dialoogiaknas, milles on kellaaeg](../../en/widgets/shots/masked-field.svg)

## Märgistuses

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

## Pythonis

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

`value` ulatub sees olevani (`field.entry.value`) mõlemas suunas.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `value` | `""` | Reas olev tekst (`entry.value` alias). |
| `label_text` | `""` | Pealdis ühe `~A~`-lõiguga. |
| `label_width` | `12` | Veerud, mille pealdis võtab enne rea algust. |
| `mask` | `""` | Kuju: `9` on numbri koht, kõik muu on literaal. |
| `base` | `10` | Milliseid numbreid koht võtab, `0` kuni `base - 1`. |
| `page_keys` | `True` | Kas PgUp ja PgDn muudavad rida kümne võrra või annavad klahvi edasi väljapoole. |
| `key` | `""` | Mida väli nime järgi muudab, lehe jaoks, mis annab oma väljadele algväärtused ja kogub need kokku. |

Selle osadel on id-d: `caption` (`Label`) ja `entry` (`MaskedLine`).

## Klahvid

Alt+täht viib klaviatuuri reale; kõik muud klahvid kuuluvad vidinale [MaskedLine](masked-line.md).

## Vaata ka

- [`MaskedField` teegi teatmikus](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
