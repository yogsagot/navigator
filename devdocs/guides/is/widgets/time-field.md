<!-- source: 2238d4e7a151 -->
# TimeField

Yfirskrift, lína sem geymir tíma og hnappurinn `▐↓▌` sem fellir niður klukkuskífu til að velja tíma af: [Field](field.md)
þar sem ferilshnappurinn er [TimeButton](time-button.md). Línan er [MaskedLine](masked-line.md) með tölustöfum á
þeim stöðum sem `time_format` gefur þeim.

![Tímareitur sem geymir 09:30:00 í svarglugga](../../en/widgets/shots/time-field.svg)

## Í ívafi

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Eins og [DateField](date-field.md) hefur `TimeField` enga eigin hæð: skrifaðu `height: 1`. `value` er texti línunnar
í stafsetningu `time_format`; settu hann þegar reiturinn hefur verið byggður.

12 tíma snið (`%I:%M %p`) er lesið og skrifað með `am`/`pm`; snið án `%S` sleppir sekúndum líka af skífunni.

## Í Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `label_text` | `""` | Yfirskriftin, með einni runu `~A~`. |
| `label_width` | `12` | Hve marga dálka yfirskriftin tekur áður en línan hefst. |
| `time_format` | `"%H:%M:%S"` | Hvernig línan stafar tíma, með sniðtáknum `strftime`. |
| `value` | `""` | Textinn í línunni (samnefni `value` í `MaskedLine` hennar). |

Börn hans hafa auðkenni: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) og `picker`
([TimeButton](time-button.md)).

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| tölustafir | Slegnir inn yfir þá staði sem sniðið gefur þeim |
| Up, Down | Stígur tímann um staðinn undir bendlinum, og fer hringinn um sólarhringinn |
| Alt+Down | Fellir niður klukkuskífuna |
| Alt+stafur | Merktur stafur yfirskriftarinnar setur fókus á línuna |

Skrefin flytjast yfir eins og á klukku: `23:59:30` og ein mínúta er `00:00:30`.

## Sjá einnig

- [`TimeField` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
