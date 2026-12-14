<!-- source: 9a294b3f4fbf -->
# DateField

Napis, vrstica z datumom in gumb `▐↓▌`, ki spusti koledar, iz katerega ga izberete: [Field](field.md), katerega gumb
zgodovine je [DateButton](date-button.md). Vrstica je [MaskedLine](masked-line.md) s števkami na mestih, ki jim jih
določi `date_format`.

![Datumsko polje z datumom 15-03-2026 v pogovornem oknu](../../en/widgets/shots/date-field.svg)

## V oznakah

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

Za razliko od [Field](field.md) `DateField` nima lastne višine: napišite `height: 1`. `value` je besedilo vrstice,
zapisano tako, kot ga zapiše `date_format`. Začetno vrednost mu dajte iz Pythona (`dialog.due.value = "15-03-2026"`) in
jo na enak način preberite nazaj; `datetime.datetime.strptime(value, format)` jo spremeni v datum.

## V Pythonu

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

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `label_text` | `""` | Napis z enim odsekom `~A~`. |
| `label_width` | `12` | Koliko stolpcev zavzame napis, preden se začne vrstica. |
| `date_format` | `"%d-%m-%Y"` | Kako vrstica zapiše datum, z direktivami funkcije `strftime`. |
| `value` | `""` | Besedilo v vrstici (vzdevek za `value` njene `MaskedLine`). |

Njegovi otroci imajo id-je: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) in `picker`
([DateButton](date-button.md)).

## Tipke

| Tipka | Kaj naredi |
|---|---|
| števke | Vnesejo se čez mesta, ki jim jih določi oblika |
| Up, Down | Premakneta datum za mesto pod kazalcem besedila: za dan ali deset, za mesec ali deset, za leto do tisoč |
| Alt+Down | Spusti koledar |
| Alt+črka | Označena črka napisa da fokus vrstici |

Premik prenaša kot koledar: `31-10-2026` in en dan je `01-11-2026`.

## Glejte tudi

- [`DateField` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
