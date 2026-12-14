<!-- source: 9a294b3f4fbf -->
# DateField

Natpis, redak s datumom i gumb `▐↓▌` koji otvara kalendar iz kojega se datum bira: [Field](field.md) čiji je gumb povijesti [DateButton](date-button.md). Redak je [MaskedLine](masked-line.md) sa znamenkama na mjestima koja im daje `date_format`.

![Polje datuma s vrijednošću 15-03-2026 u dijaloškom okviru](../../en/widgets/shots/date-field.svg)

## U označavanju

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

Za razliku od [Field](field.md), `DateField` nema vlastitu visinu: napišite `height: 1`. `value` je tekst retka, zapisan kako ga piše `date_format`. Početnu vrijednost zadajte iz Pythona (`dialog.due.value = "15-03-2026"`) i pročitajte je na isti način; `datetime.datetime.strptime(value, format)` pretvara je u datum.

## U Pythonu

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

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `label_text` | `""` | Natpis, s jednim nizom `~A~`. |
| `label_width` | `12` | Koliko stupaca natpis zauzima prije nego što redak počne. |
| `date_format` | `"%d-%m-%Y"` | Kako redak zapisuje datum, direktivama funkcije `strftime`. |
| `value` | `""` | Tekst u retku (alias svojstva `value` njegova `MaskedLine`). |

Njegova djeca imaju id-ove: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) i `picker` ([DateButton](date-button.md)).

## Tipke

| Tipka | Što radi |
|---|---|
| znamenke | Upisuju se preko mjesta koja im format daje |
| Up, Down | Mijenjaju datum za korak mjesta pod pokazivačem teksta: dan ili deset, mjesec ili deset, godinu do tisuću |
| Alt+Down | Otvara kalendar |
| Alt+slovo | Označeno slovo natpisa daje fokus retku |

Koraci se prenose kao u kalendaru: `31-10-2026` i jedan dan daju `01-11-2026`.

## Vidi također

- [`DateField` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
