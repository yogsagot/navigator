<!-- source: 5cc31465d886 -->
# ChoiceField

Pealdis, [ChoiceLine](choice-line.md) ja nupp `▐↓▌`, mis avab selle valikute loendi, ühes reas: [Field](field.md),
mille väärtus saab olla ainult üks fikseeritud loendist. Ainult märgistus, kolmest koosnev `HorizontalLayout`.

![Kaks valikuvälja dialoogiaknas, omanik „root“ ja grupp „staff“](../../en/widgets/shots/choice-field.svg)

## Märgistuses

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## Pythonis

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` ja `choices` on rea ja nupu omaduste aliased, nii et kutsuja ei pea kunagi sisse ulatuma:
`dialog.owner.value`. Alias jõuab sihtmärgini alles siis, kui väli on oma lapsed ehitanud, seega määrake need pärast
konstrueerimist, mitte konstruktori võtmesõnaargumentidena.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `label_text` | `""` | Pealdis, milles üks `~A~` täht viib fookuse reale. |
| `label_width` | `12` | Veerud, mille pealdis enne rida võtab. |
| `value` | `""` | Tekst reas: üks väärtustest `choices` või see, millega see algväärtustati. |
| `choices` | `[]` | Mida nupp avanevas loendis näitab. |
| `key` | `""` | Mida see nime järgi muudab, lehe jaoks, mis oma väljad algväärtustab ja kokku kogub. |

See on üks rida kõrge; ärge kirjutage selle alla `height: 1`. Lapsed on `caption`, `entry` ja `history`.

## Klahvid

Nagu [ChoiceLine](choice-line.md)-il: iga klahv peale Tab, Shift+Tab, Esc, Up, Down ja Alt+tähe avab loendi,
prinditav klahv otsib sellest. Alt ja pealdise täht viivad klaviatuuri reale.

## Vaata ka

- [`ChoiceField` teegi teatmikus](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialoogiaknad ja juhtelemendid](../09-dialogs-and-controls.md)
