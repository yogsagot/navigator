<!-- source: 9a294b3f4fbf -->
# DateField

Egy felirat, egy dátumot tartalmazó sor és a `▐↓▌` gomb, amely legördít egy naptárat, hogy abból válasszon: egy
[Field](field.md), amelynek az előzménygombja egy [DateButton](date-button.md). A sor egy
[MaskedLine](masked-line.md), a számjegyekkel azokon a helyeken, amelyeket a `date_format` megad.

![Dátummező párbeszédablakban, benne a 15-03-2026 dátummal](../../en/widgets/shots/date-field.svg)

## A jelölőnyelvben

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

A [Field](field.md)-del ellentétben a `DateField`-nek nincs saját magassága: írja ki a `height: 1` sort. A
`value` a sor szövege, a `date_format` írásmódjában. Pythonból adjon neki kezdőértéket
(`dialog.due.value = "15-03-2026"`), és ugyanígy olvassa vissza; a `datetime.datetime.strptime(value, format)`
dátummá alakítja.

## Pythonban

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

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `label_text` | `""` | A felirat, egy `~A~` szakasszal. |
| `label_width` | `12` | Hány oszlopot foglal a felirat, mielőtt a sor kezdődik. |
| `date_format` | `"%d-%m-%Y"` | Hogyan írja a sor a dátumot, a `strftime` direktíváival. |
| `value` | `""` | A sor szövege (a `MaskedLine`-ja `value` tulajdonságának álneve). |

Gyermekeinek azonosítója van: `caption` (a [Label](label.md)), `entry` (a [MaskedLine](masked-line.md)) és
`picker` (a [DateButton](date-button.md)).

## Billentyűk

| Billentyű | Mit csinál |
|---|---|
| számjegyek | A formátum által megadott helyekre gépelődnek |
| Up, Down | A dátumot a beszúrási jel alatti helyiérték szerint lépteti: egy vagy tíz nappal, egy vagy tíz hónappal, egy évvel egészen ezerig |
| Alt+Down | Legördíti a naptárat |
| Alt+betű | A felirat jelölt betűje a sorra viszi a fókuszt |

A léptetés úgy visz át, ahogy egy naptár: `31-10-2026` meg egy nap az `01-11-2026`.

## Lásd még

- [`DateField` a könyvtári referenciában](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
