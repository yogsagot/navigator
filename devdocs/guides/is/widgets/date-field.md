<!-- source: 9a294b3f4fbf -->
# DateField

Yfirskrift, lína sem geymir dagsetningu og hnappurinn `▐↓▌` sem fellir niður dagatal til að velja hana úr: [Field](field.md) þar sem ferilshnappurinn er [DateButton](date-button.md). Línan er [MaskedLine](masked-line.md) með tölustafi á þeim stöðum sem `date_format` gefur þeim.

![Dagsetningarreitur sem geymir 15-03-2026 í svarglugga](../../en/widgets/shots/date-field.svg)

## Í ívafi

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

Ólíkt [Field](field.md) hefur `DateField` enga eigin hæð: skrifaðu `height: 1`. `value` er texti línunnar, ritaður eins og `date_format` segir til um. Gefðu því upphafsgildi úr Python (`dialog.due.value = "15-03-2026"`) og lestu það til baka á sama hátt; `datetime.datetime.strptime(value, format)` breytir því í dagsetningu.

## Í Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `label_text` | `""` | Yfirskriftin, með einni `~A~`-runu. |
| `label_width` | `12` | Hve marga dálka yfirskriftin tekur áður en línan byrjar. |
| `date_format` | `"%d-%m-%Y"` | Hvernig línan ritar dagsetningu, með sniðtáknum `strftime`. |
| `value` | `""` | Textinn í línunni (samnefni fyrir `value` í `MaskedLine` hennar). |

Börn hans hafa auðkenni: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) og `picker` ([DateButton](date-button.md)).

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| tölustafir | Slegnir inn yfir þá staði sem sniðið gefur þeim |
| Up, Down | Færa dagsetninguna um þann hluta sem er undir bendlinum: dag eða tíu, mánuð eða tíu, ár allt upp í þúsund |
| Alt+Down | Fella niður dagatalið |
| Alt+stafur | Merktur stafur yfirskriftarinnar færir fókus á línuna |

Skrefin flytjast yfir eins og í dagatali: `31-10-2026` og einn dagur verður `01-11-2026`.

## Sjá einnig

- [`DateField` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
