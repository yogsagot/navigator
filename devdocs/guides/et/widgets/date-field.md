<!-- source: 9a294b3f4fbf -->
# DateField

Pealdis, kuupäeva hoidev rida ja nupp `▐↓▌`, mis avab kalendri, kust kuupäev valida: [Field](field.md), mille
ajaloo nupp on [DateButton](date-button.md). Rida on [MaskedLine](masked-line.md), mille numbrid on kohtadel, mille
`date_format` neile annab.

![Kuupäevaväli väärtusega 15-03-2026 dialoogiaknas](../../en/widgets/shots/date-field.svg)

## Märgistuses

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

Erinevalt vidinast [Field](field.md) pole klassil `DateField` oma kõrgust: kirjutage `height: 1`. `value` on rea tekst
`date_format`-i kirjapildis. Andke sellele algväärtus Pythonist (`dialog.due.value = "15-03-2026"`) ja lugege see
samamoodi tagasi; `datetime.datetime.strptime(value, format)` teeb sellest kuupäeva.

## Pythonis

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

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `label_text` | `""` | Pealdis ühe `~A~`-lõiguga. |
| `label_width` | `12` | Mitu veergu pealdis võtab enne rea algust. |
| `date_format` | `"%d-%m-%Y"` | Kuidas rida kuupäeva kirjutab, `strftime`-i direktiivides. |
| `value` | `""` | Reas olev tekst (selle `MaskedLine`-i `value` alias). |

Selle lastel on id-d: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ja `picker`
([DateButton](date-button.md)).

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| numbrid | Kirjutatakse üle kohtade, mille vorming neile annab |
| Up, Down | Muudab kuupäeva tekstikursori all oleva koha võrra: päev või kümme, kuu või kümme, aasta kuni tuhandeni |
| Alt+Down | Avab kalendri |
| Alt+täht | Pealdise märgitud täht viib fookuse reale |

Sammud kanduvad üle nagu kalendris: `31-10-2026` pluss üks päev on `01-11-2026`.

## Vaata ka

- [`DateField` teegi teatmikus](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
