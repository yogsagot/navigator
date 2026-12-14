<!-- source: 5cc31465d886 -->
# ChoiceField

Paraksts, [ChoiceLine](choice-line.md) un poga `▐↓▌`, kas nolaiž tās izvēles, vienā rindā: [Field](field.md), kura
vērtība var būt tikai viena no fiksēta saraksta. Tikai iezīmēšana, trīs logrīku `HorizontalLayout`.

![Divi izvēles lauki dialogā, īpašnieks „root” un grupa „staff”](../../en/widgets/shots/choice-field.svg)

## Iezīmēšanā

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

`value` un `choices` ir rindas un pogas īpašību aizstājvārdi, tāpēc izsaucējs nekad nesniedzas iekšā:
`dialog.owner.value`. Aizstājvārds sasniedz savu mērķi tikai tad, kad lauks ir izveidojis savus bērnus, tāpēc
iestatiet tos pēc tā izveides, nevis kā konstruktora atslēgvārdus.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `label_text` | `""` | Paraksts ar vienu `~A~` burtu, kas fokusē rindu. |
| `label_width` | `12` | Kolonnas, ko paraksts aizņem pirms rindas. |
| `value` | `""` | Teksts rindā: viena no `choices` vai tas, ar ko tā sākotnēji aizpildīta. |
| `choices` | `[]` | Tas, ko poga nolaiž. |
| `key` | `""` | Ko tas rediģē, pēc nosaukuma, lapai, kas aizpilda un savāc savus laukus. |

Tas ir vienu rindu augsts; nerakstiet zem tā `height: 1`. Bērni ir `caption`, `entry` un `history`.

## Taustiņi

Kā [ChoiceLine](choice-line.md): katrs taustiņš, izņemot Tab, Shift+Tab, Esc, Up, Down un Alt+burtu, nolaiž
sarakstu, un drukājams taustiņš tajā meklē. Alt un paraksta burts ieliek tastatūru rindā.

## Skatīt arī

- [`ChoiceField` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
