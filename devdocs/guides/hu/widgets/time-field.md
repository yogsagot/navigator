<!-- source: 2238d4e7a151 -->
# TimeField

Egy felirat, egy időpontot tartalmazó sor és a `▐↓▌` gomb, amely egy óralapot gördít le, hogy arról válasszon: egy
[Field](field.md), amelynek előzménygombja egy [TimeButton](time-button.md). A sor egy
[MaskedLine](masked-line.md), számjegyekkel azokon a helyeken, amelyeket a `time_format` megad.

![Egy időmező 09:30:00 értékkel egy párbeszédablakban](../../en/widgets/shots/time-field.svg)

## A jelölőnyelvben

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

Ahogyan egy [DateField](date-field.md), a `TimeField` sem rendelkezik saját magassággal: írja be: `height: 1`. A
`value` a sor szövege a `time_format` írásmódjában; akkor állítsa be, amikor a mező már elkészült.

A 12 órás formátumot (`%I:%M %p`) `am`/`pm` jelöléssel olvassa és írja; a `%S` nélküli formátum a másodperceket az
óralapról is elhagyja.

## Pythonban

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

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `label_text` | `""` | A felirat, egy `~A~` szakasszal. |
| `label_width` | `12` | Hány oszlopot foglal el a felirat, mielőtt a sor kezdődik. |
| `time_format` | `"%H:%M:%S"` | Hogyan írja a sor az időpontot, az `strftime` direktíváival. |
| `value` | `""` | A sor szövege (a `MaskedLine`-ja `value` értékének álneve). |

A gyermekeinek azonosítója van: `caption` (a [Label](label.md)), `entry` (a [MaskedLine](masked-line.md)) és
`picker` (a [TimeButton](time-button.md)).

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| számjegyek | A formátum által megadott helyekre gépelve felülírják azokat |
| Up, Down | Az időt a beszúrási jel alatti helyiértékkel lépteti, a napon körbefordulva |
| Alt+Down | Legördíti az óralapot |
| Alt+betű | A felirat jelölt betűje a sorra helyezi a fókuszt |

A léptetés úgy visz át, ahogyan egy óra: `23:59:30` plusz egy perc `00:00:30`.

## Lásd még

- [`TimeField` a könyvtári referenciában](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
