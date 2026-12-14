<!-- source: 5cc31465d886 -->
# ChoiceField

Popis, [ChoiceLine](choice-line.md) a tlačidlo `▐↓▌`, ktoré rozbalí jeho voľby, v jednom riadku: [Field](field.md),
ktorého hodnota môže byť len jedna z pevného zoznamu. Iba značkovanie, `HorizontalLayout` troch prvkov.

![Dve polia s voľbou v dialógovom okne, vlastník „root“ a skupina „staff“](../../en/widgets/shots/choice-field.svg)

## V značkovaní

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

## V Pythone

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

`value` a `choices` sú aliasy hodnôt riadku a tlačidla, takže volajúci nikdy nesiaha dovnútra:
`dialog.owner.value`. Alias dosiahne svoj cieľ až potom, čo pole vytvorí svojich potomkov, preto ich nastavte po jeho
vytvorení, nie ako kľúčové slová konštruktora.

## Vlastnosti

| Vlastnosť | Predvolená hodnota | Čo to je |
|---|---|---|
| `label_text` | `""` | Popis s jedným písmenom `~A~`, ktoré dá fokus riadku. |
| `label_width` | `12` | Stĺpce, ktoré popis zaberá pred riadkom. |
| `value` | `""` | Text v riadku: jedna z `choices` alebo to, čím bol naplnený. |
| `choices` | `[]` | Čo tlačidlo rozbalí. |
| `key` | `""` | Čo upravuje, podľa názvu, pre stránku, ktorá svoje polia napĺňa a zbiera. |

Je vysoké jeden riadok; nepíšte podeň `height: 1`. Potomkovia sú `caption`, `entry` a `history`.

## Klávesy

Ako pri [ChoiceLine](choice-line.md): každý kláves okrem Tab, Shift+Tab, Esc, Up, Down a Alt+písmeno rozbalí zoznam,
tlačiteľný v ňom hľadá. Alt a písmeno popisu presunú klávesnicu do riadku.

## Pozri tiež

- [`ChoiceField` v referenčnej príručke knižnice](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md)
