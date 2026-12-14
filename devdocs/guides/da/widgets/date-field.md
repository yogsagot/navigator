<!-- source: 9a294b3f4fbf -->
# DateField

En tekst, en linje med en dato og knappen `▐↓▌`, der folder en kalender ud at vælge fra: et
[Field](field.md), hvis historikknap er en [DateButton](date-button.md). Linjen er en
[MaskedLine](masked-line.md) med cifre på de pladser, `date_format` giver dem.

![Et datofelt med 15-03-2026 i en dialogboks](../../en/widgets/shots/date-field.svg)

## I markup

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

I modsætning til et [Field](field.md) har et `DateField` ingen egen højde: skriv `height: 1`. `value` er linjens
tekst, stavet efter `date_format`. Sæt startværdien fra Python (`dialog.due.value = "15-03-2026"`)
og læs den tilbage på samme måde; `datetime.datetime.strptime(value, format)` gør den til en dato.

## I Python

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

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `label_text` | `""` | Teksten, med ét `~A~`-afsnit. |
| `label_width` | `12` | Hvor mange kolonner teksten optager, før linjen begynder. |
| `date_format` | `"%d-%m-%Y"` | Hvordan linjen staver en dato, med `strftime`'s direktiver. |
| `value` | `""` | Teksten i linjen (et alias for dens `MaskedLine`'s `value`). |

Dens børn har id'er: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) og `picker`
([DateButton](date-button.md)).

## Taster

| Tast | Hvad den gør |
|---|---|
| cifre | Skrives hen over de pladser, formatet giver dem |
| Up, Down | Flytter datoen med pladsen under caret (tekstmarkøren): en dag eller ti, en måned eller ti, et år op til tusind |
| Alt+Down | Folder kalenderen ud |
| Alt+bogstav | Tekstens markerede bogstav giver linjen fokus |

Trinene går videre, som en kalender gør: `31-10-2026` plus en dag er `01-11-2026`.

## Se også

- [`DateField` i biblioteksreferencen](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
