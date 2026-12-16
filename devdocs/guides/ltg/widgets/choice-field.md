<!-- source: 5cc31465d886 -->
# ChoiceField

Paraksts, [ChoiceLine](choice-line.md) i poga `▐↓▌`, kura izmat juos izvēli, vīnā rindā: [Field](field.md), kura vierteiba var byut tikai vīna nu nūteikta saroksta. Tikai īzeimēšona, `HorizontalLayout` nu trejim.

![Divi izvēlis lauki dialogā, eipašnīks „root” i grupa „staff”](../../en/widgets/shots/choice-field.svg)

## Īzeimēšonā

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

## Python kodā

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

`value` i `choices` ir rindys i pogys eipašeibu aliasi, tuopēc izsaucējam nikod navajag leist vydā: `dialog.owner.value`. Aliass sasnīdz sovu mierki tikai tod, kod lauks ir izveidojis sovus bārnus, tuopēc pīškirit jūs piec lauka izveiduošonys, na kai konstruktora atslāgvuorda argumentus.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `label_text` | `""` | Paraksts ar vīnu `~A~` burtu, kurs dūd rindai fokusu. |
| `label_width` | `12` | Kolonys, kuruos paraksts aizjem pyrms rindys. |
| `value` | `""` | Teksts rindā: vīns nu `choices` voi tys, ar kū jis beja suoku vierteiba. |
| `choices` | `[]` | Kū poga izmat. |
| `key` | `""` | Kū jis rediģej, piec vuorda, lopai, kura pīškir suoku vierteibys sovim laukim i tūs savuoc. |

Jis ir vīnys rindys augstuma; narokstit zam juo `height: 1`. Bārni ir `caption`, `entry` i `history`.

## Tausteni

Kai [ChoiceLine](choice-line.md): kotrs tausteņs, izjamūt Tab, Shift+Tab, Esc, Up, Down i Alt+burtu, izmat sarokstu, a drukojams tausteņs tymā meklej. Alt i paraksta burts līk tastaturu rindā.

## Verīs ari

- [`ChoiceField` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
