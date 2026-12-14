<!-- source: 9a294b3f4fbf -->
# DateField

Antraštė, eilutė su data ir mygtukas `▐↓▌`, išskleidžiantis kalendorių, iš kurio datą galima pasirinkti:
[Field](field.md), kurio istorijos mygtukas yra [DateButton](date-button.md). Eilutė yra
[MaskedLine](masked-line.md) su skaitmenimis tose vietose, kurias jiems skiria `date_format`.

![Datos laukas su 15-03-2026 dialogo lange](../../en/widgets/shots/date-field.svg)

## Žymėjime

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

Kitaip nei [Field](field.md), `DateField` neturi savo aukščio: parašykite `height: 1`. `value` yra eilutės tekstas,
užrašytas pagal `date_format`. Pradinę reikšmę nustatykite iš Python (`dialog.due.value = "15-03-2026"`) ir taip pat
ją perskaitykite; `datetime.datetime.strptime(value, format)` paverčia ją data.

## Python kalba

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

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `label_text` | `""` | Antraštė su viena `~A~` seka. |
| `label_width` | `12` | Kiek stulpelių užima antraštė prieš prasidedant eilutei. |
| `date_format` | `"%d-%m-%Y"` | Kaip eilutė užrašo datą, `strftime` direktyvomis. |
| `value` | `""` | Eilutės tekstas (jos `MaskedLine` `value` pseudonimas). |

Jo vaikai turi id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) ir `picker`
([DateButton](date-button.md)).

## Klavišai

| Klavišas | Ką jis daro |
|---|---|
| skaitmenys | Įrašomi į vietas, kurias jiems skiria formatas |
| Up, Down | Keičia datą pagal vietą po teksto žymekliu: diena arba dešimt, mėnuo arba dešimt, metai iki tūkstančio |
| Alt+Down | Išskleidžia kalendorių |
| Alt+raidė | Pažymėta antraštės raidė perkelia fokusą į eilutę |

Keičiant reikšmė perkeliama kaip kalendoriuje: `31-10-2026` plius diena yra `01-11-2026`.

## Taip pat žr.

- [`DateField` bibliotekos žinyne](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
