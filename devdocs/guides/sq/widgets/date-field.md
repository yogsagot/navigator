<!-- source: 9a294b3f4fbf -->
# DateField

Një titull, një rresht që mban një datë dhe butoni `▐↓▌` që hap poshtë një kalendar për ta zgjedhur prej tij: një
[Field](field.md), butoni i historikut i të cilit është një [DateButton](date-button.md). Rreshti është një
[MaskedLine](masked-line.md) me shifra në vendet që u jep `date_format`.

![Një fushë date që mban 15-03-2026 në një kuti dialogu](../../en/widgets/shots/date-field.svg)

## Në shënjim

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

Ndryshe nga një [Field](field.md), një `DateField` nuk ka lartësi të vetën: shkruani `height: 1`. `value` është teksti
i rreshtit, i shkruar sipas `date_format`. Jepini vlerën fillestare nga Python (`dialog.due.value = "15-03-2026"`) dhe
lexojeni po ashtu; `datetime.datetime.strptime(value, format)` e kthen në datë.

## Në Python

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

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `label_text` | `""` | Titulli, me një varg `~A~`. |
| `label_width` | `12` | Sa kolona zë titulli para se të fillojë rreshti. |
| `date_format` | `"%d-%m-%Y"` | Si e shkruan rreshti një datë, me direktivat e `strftime`. |
| `value` | `""` | Teksti në rresht (pseudonim i `value` të `MaskedLine`-it të tij). |

Fëmijët e tij kanë id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) dhe `picker`
([DateButton](date-button.md)).

## Tastet

| Tasti | Çfarë bën |
|---|---|
| shifrat | Shtypen mbi vendet që u jep formati |
| Up, Down | E ndryshojnë datën me hapin e vendit nën kursorin e tekstit: një ditë ose dhjetë, një muaj ose dhjetë, një vit deri në një mijë |
| Alt+Down | Hap poshtë kalendarin |
| Alt+shkronja | Shkronja e shënuar e titullit i jep fokusin rreshtit |

Hapi bart si në kalendar: `31-10-2026` plus një ditë jep `01-11-2026`.

## Shihni edhe

- [`DateField` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
