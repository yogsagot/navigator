<!-- source: 36b89890519f -->
# MaskedField

Başlıq və [MaskedLine](masked-line.md) yan-yana: sabit yerlərdə rəqəmlər və başqa heç nə.
[Field](field.md)-in forması, tarixçə düyməsi olmadan.

![Dialoqda vaxt saxlayan maskalı sahə](../../en/widgets/shots/masked-field.svg)

## Nişanlamada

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

## Python-da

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

`value` içərisindəki sətrə (`field.entry.value`) hər iki istiqamətdə çatır.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `value` | `""` | Sətirdəki mətn (`entry.value`-nun ləqəbi). |
| `label_text` | `""` | Bir `~A~` hissəsi olan başlıq. |
| `label_width` | `12` | Sətir başlamazdan əvvəl başlığın tutduğu sütunlar. |
| `mask` | `""` | Forma: `9` rəqəmin yeri, qalan hər şey hərfi simvol. |
| `base` | `10` | Bir yerin hansı rəqəmləri qəbul etdiyi, `0`-dan `base - 1`-ə qədər. |
| `page_keys` | `True` | PgUp və PgDn-in sətri on-on dəyişib-dəyişmədiyi və ya xaricə ötürüldüyü. |
| `key` | `""` | Sahələrini dolduran və toplayan səhifə üçün sahənin adla nəyi redaktə etdiyi. |

Onun hissələrinin id-ləri var: `caption` (`Label`) və `entry` (`MaskedLine`).

## Düymələr

Alt+hərf klaviaturanı sətrə keçirir; qalan bütün düymələr [MaskedLine](masked-line.md)-ındır.

## Həmçinin baxın

- [`MaskedField` kitabxana arayışında](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
