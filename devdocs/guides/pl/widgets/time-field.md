<!-- source: 2238d4e7a151 -->
# TimeField

Podpis, wiersz z godziną i przycisk `▐↓▌`, który rozwija tarczę zegara do wybrania godziny: [Field](field.md),
którego przycisk historii to [TimeButton](time-button.md). Wiersz to [MaskedLine](masked-line.md) z cyframi w
miejscach, które wyznacza `time_format`.

![Pole godziny z 09:30:00 w oknie dialogowym](../../en/widgets/shots/time-field.svg)

## W znacznikach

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

Podobnie jak [DateField](date-field.md), `TimeField` nie ma własnej wysokości: należy napisać `height: 1`. `value` to
tekst wiersza w zapisie `time_format`; ustawia się go po zbudowaniu pola.

Format 12-godzinny (`%I:%M %p`) jest odczytywany i zapisywany z `am`/`pm`; format bez `%S` pomija sekundy także na
tarczy.

## W Pythonie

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

## Właściwości

| Właściwość | Domyślnie | Co to jest |
|---|---|---|
| `label_text` | `""` | Podpis z jednym fragmentem `~A~`. |
| `label_width` | `12` | Ile kolumn zajmuje podpis, zanim zacznie się wiersz. |
| `time_format` | `"%H:%M:%S"` | Jak wiersz zapisuje godzinę, w dyrektywach `strftime`. |
| `value` | `""` | Tekst w wierszu (alias `value` jego `MaskedLine`). |

Jego dzieci mają identyfikatory: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) i `picker`
([TimeButton](time-button.md)).

## Klawisze

| Klawisz | Co robi |
|---|---|
| cyfry | Wpisywane w miejsca, które wyznacza format |
| Up, Down | Zmienia godzinę o jednostkę miejsca pod karetką, z zawijaniem w obrębie doby |
| Alt+Down | Rozwija tarczę zegara |
| Alt+litera | Wyróżniona litera podpisu ustawia fokus na wierszu |

Zmiana przenosi jak w zegarze: `23:59:30` plus minuta to `00:00:30`.

## Zobacz też

- [`TimeField` w dokumentacji biblioteki](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md)
