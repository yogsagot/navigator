<!-- source: 5cc31465d886 -->
# ChoiceField

Natpis, [ChoiceLine](choice-line.md) i gumb `▐↓▌` koji spušta njegove izbore, u jednom retku: [Field](field.md) čija
vrijednost može biti samo jedna sa stalnog popisa. Samo označavanje, `HorizontalLayout` od tri djeteta.

![Dva polja izbora u dijaloškom okviru, vlasnik „root“ i grupa „staff“](../../en/widgets/shots/choice-field.svg)

## U označavanju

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

## U Pythonu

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

`value` i `choices` su aliasi svojstava retka i gumba, pa pozivatelj nikad ne posiže unutra: `dialog.owner.value`.
Alias dosiže svoj cilj tek kad polje izgradi svoju djecu, pa ih postavite nakon konstruiranja, a ne kao ključne
argumente konstruktora.

## Svojstva

| Svojstvo | Zadano | Što je |
|---|---|---|
| `label_text` | `""` | Natpis, s jednim slovom `~A~` koje fokusira redak. |
| `label_width` | `12` | Stupci koje natpis zauzima ispred retka. |
| `value` | `""` | Tekst u retku: jedan od `choices` ili ono čime je dobio početnu vrijednost. |
| `choices` | `[]` | Ono što gumb spušta. |
| `key` | `""` | Ono što uređuje, po nazivu, za stranicu koja svojim poljima daje početne vrijednosti i skuplja ih. |

Visok je jedan redak; ne pišite `height: 1` ispod njega. Djeca su `caption`, `entry` i `history`.

## Tipke

Kao kod [ChoiceLine](choice-line.md): svaka tipka osim Tab, Shift+Tab, Esc, Up, Down i Alt+slovo spušta popis, a
tipka koja ispisuje znak pretražuje ga. Alt i slovo natpisa stavljaju tipkovnicu u redak.

## Vidi također

- [`ChoiceField` u referentnom priručniku knjižnice](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md)
