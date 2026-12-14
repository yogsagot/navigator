<!-- source: 36b89890519f -->
# MaskedField

Antraštė ir [MaskedLine](masked-line.md) greta: skaitmenys fiksuotose vietose ir nieko daugiau.
[Field](field.md) forma, tik be istorijos mygtuko.

![Laukas su šablonu dialogo lange, kuriame laikas](../../en/widgets/shots/masked-field.svg)

## Žymėjime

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

## Python kalba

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

`value` abiem kryptimis pasiekia vidinę eilutę (`field.entry.value`).

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `value` | `""` | Eilutės tekstas (`entry.value` pseudonimas). |
| `label_text` | `""` | Antraštė su viena `~A~` seka. |
| `label_width` | `12` | Stulpeliai, kuriuos užima antraštė prieš prasidedant eilutei. |
| `mask` | `""` | Forma: `9` – skaitmens vieta, visa kita – literalas. |
| `base` | `10` | Kokius skaitmenis priima vieta, nuo `0` iki `base - 1`. |
| `page_keys` | `True` | Ar PgUp ir PgDn keičia eilutę dešimčia, ar perduoda klavišą toliau išorėn. |
| `key` | `""` | Ką laukas redaguoja, pagal pavadinimą, puslapiui, kuris užpildo ir surenka savo laukus. |

Jo dalys turi id: `caption` (`Label`) ir `entry` (`MaskedLine`).

## Klavišai

Alt+raidė perkelia klaviatūrą į eilutę; visi kiti klavišai priklauso [MaskedLine](masked-line.md).

## Taip pat žr.

- [`MaskedField` bibliotekos žinyne](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
