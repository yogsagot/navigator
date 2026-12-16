<!-- source: 5cc31465d886 -->
# ChoiceField

Një titull, një [ChoiceLine](choice-line.md) dhe butoni `▐↓▌` që hap listën e zgjedhjeve të tij, në një rresht: një [Field](field.md) vlera e të cilit mund të jetë vetëm një nga një listë e fiksuar. Vetëm shënjim, një `HorizontalLayout` me tre fëmijë.

![Dy fusha zgjedhjeje në një kuti dialogu, pronari "root" dhe grupi "staff"](../../en/widgets/shots/choice-field.svg)

## Në shënjim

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

## Në Python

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

`value` dhe `choices` janë pseudonime (alias) të atyre të rreshtit dhe të butonit, kështu që thirrësi nuk ka nevojë të futet brenda: `dialog.owner.value`. Një pseudonim e arrin objektivin e vet vetëm pasi fusha të ketë ndërtuar fëmijët e saj, prandaj caktojini pas krijimit, jo si argumente me fjalë kyçe të konstruktorit.

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `label_text` | `""` | Titulli, me një shkronjë `~A~` që i jep fokusin rreshtit. |
| `label_width` | `12` | Kolonat që zë titulli para rreshtit. |
| `value` | `""` | Teksti në rresht: një nga `choices`, ose ai me të cilin u mbush në fillim. |
| `choices` | `[]` | Çfarë shfaq butoni kur hap listën. |
| `key` | `""` | Çfarë redakton, me emër, për një faqe që mbush dhe mbledh fushat e saj. |

Është një rresht e lartë; mos shkruani `height: 1` nën të. Fëmijët janë `caption`, `entry` dhe `history`.

## Tastet

Si te [ChoiceLine](choice-line.md): çdo tast përveç Tab, Shift+Tab, Esc, Up, Down dhe Alt+shkronja e hap listën, dhe një tast që shtyp një shkronjë kërkon në të. Alt dhe shkronja e titullit e çojnë tastierën te rreshti.

## Shihni edhe

- [`ChoiceField` në referencën e bibliotekës](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Kutitë e dialogut dhe kontrollet](../09-dialogs-and-controls.md)
