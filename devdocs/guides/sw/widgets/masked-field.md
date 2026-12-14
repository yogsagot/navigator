<!-- source: 36b89890519f -->
# MaskedField

Maelezo na [MaskedLine](masked-line.md) kando kwa kando: tarakimu katika nafasi zisizobadilika, na hakuna kingine. Umbo la [Field](field.md), bila kitufe cha historia.

![Sehemu yenye kinyago katika kisanduku cha mazungumzo ikishikilia wakati](../../en/widgets/shots/masked-field.svg)

## Katika markup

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

## Katika Python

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

`value` hufikia mstari ulio ndani (`field.entry.value`) pande zote mbili.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `value` | `""` | Maandishi yaliyo katika mstari (jina mbadala la `entry.value`). |
| `label_text` | `""` | Maelezo, yenye mfuatano mmoja wa `~A~`. |
| `label_width` | `12` | Safuwima ambazo maelezo huchukua kabla mstari haujaanza. |
| `mask` | `""` | Umbo: `9` ni nafasi ya tarakimu, kitu kingine chochote ni herufi halisi. |
| `base` | `10` | Tarakimu zipi nafasi hukubali, `0` hadi `base - 1`. |
| `page_keys` | `True` | Kama PgUp na PgDn hubadilisha mstari kwa hatua za kumi, au huvipitisha nje. |
| `key` | `""` | Kile ambacho sehemu huhariri, kwa jina, kwa ukurasa unaojaza na kukusanya sehemu zake. |

Sehemu zake za ndani zina vitambulisho: `caption` (`Label`) na `entry` (`MaskedLine`).

## Vitufe

Alt+herufi huweka kibodi katika mstari; kila kitufe kingine ni cha [MaskedLine](masked-line.md).

## Tazama pia

- [`MaskedField` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
