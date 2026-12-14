<!-- source: 9a294b3f4fbf -->
# DateField

Başlıq, tarix saxlayan sətir və tarixi seçmək üçün təqvim açan `▐↓▌` düyməsi: bu, [Field](field.md)-dir, yalnız
tarixçə düyməsi [DateButton](date-button.md)-dır. Sətir rəqəmləri `date_format`-ın verdiyi yerlərdə saxlayan
[MaskedLine](masked-line.md)-dır.

![Dialoqda 15-03-2026 tarixini saxlayan tarix sahəsi](../../en/widgets/shots/date-field.svg)

## Nişanlamada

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

[Field](field.md)-dən fərqli olaraq `DateField`-in öz hündürlüyü yoxdur: `height: 1` yazın. `value` sətrin mətnidir,
`date_format`-ın yazılışında. Onu Python-dan doldurun (`dialog.due.value = "15-03-2026"`) və eyni yolla geri oxuyun;
`datetime.datetime.strptime(value, format)` onu tarixə çevirir.

## Python-da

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

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `label_text` | `""` | Bir `~A~` hissəsi olan başlıq. |
| `label_width` | `12` | Sətir başlamazdan əvvəl başlığın tutduğu sütunların sayı. |
| `date_format` | `"%d-%m-%Y"` | Sətrin tarixi necə yazdığı, `strftime`-ın direktivləri ilə. |
| `value` | `""` | Sətirdəki mətn (onun `MaskedLine`-ının `value`-sunun ləqəbi). |

Uşaq elementlərinin id-ləri var: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) və `picker`
([DateButton](date-button.md)).

## Düymələr

| Düymə | Nə edir |
|---|---|
| rəqəmlər | Formatın onlara verdiyi yerlərin üzərinə yazılır |
| Up, Down | Tarixi karetin altındakı hissə qədər dəyişir: bir və ya on gün, bir və ya on ay, bir ildən min ilə qədər |
| Alt+Down | Təqvimi açır |
| Alt+hərf | Başlığın işarələnmiş hərfi sətrə fokus verir |

Addımlama təqvimdəki kimi keçir: `31-10-2026` üstəgəl bir gün `01-11-2026` olur.

## Həmçinin baxın

- [`DateField` kitabxana arayışında](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialoqlar və idarəetmə elementləri](../09-dialogs-and-controls.md)
