<!-- source: 9a294b3f4fbf -->
# DateField

En tekst, en linje som holder en dato, og knappen `▐↓▌` som folder ut en kalender å velge en fra: et
[Field](field.md) der historikknappen er en [DateButton](date-button.md). Linjen er en
[MaskedLine](masked-line.md) med sifre på plassene `date_format` gir dem.

![Et datofelt med 15-03-2026 i en dialogboks](../../en/widgets/shots/date-field.svg)

## I markering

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

I motsetning til et [Field](field.md) har en `DateField` ingen egen høyde: skriv `height: 1`. `value` er linjens tekst,
stavet slik `date_format` gjør det. Gi den en startverdi fra Python (`dialog.due.value = "15-03-2026"`) og les den
tilbake på samme måte; `datetime.datetime.strptime(value, format)` gjør den om til en dato.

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

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `label_text` | `""` | Teksten, med én `~A~`-markering. |
| `label_width` | `12` | Hvor mange kolonner teksten tar før linjen begynner. |
| `date_format` | `"%d-%m-%Y"` | Hvordan linjen staver en dato, med direktivene til `strftime`. |
| `value` | `""` | Teksten i linjen (et alias for `value` i dens `MaskedLine`). |

Barna har id-er: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) og `picker`
([DateButton](date-button.md)).

## Taster

| Tast | Hva den gjør |
|---|---|
| sifre | Skrives over plassene formatet gir dem |
| Up, Down | Endrer datoen etter plassen under skrivemerket: en dag eller ti, en måned eller ti, et år opptil tusen |
| Alt+Down | Folder ut kalenderen |
| Alt+bokstav | Tekstens markerte bokstav gir fokus til linjen |

Trinnene går videre slik en kalender gjør: `31-10-2026` pluss en dag er `01-11-2026`.

## Se også

- [`DateField` i bibliotekreferansen](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
