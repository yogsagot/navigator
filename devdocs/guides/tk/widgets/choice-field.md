<!-- source: 5cc31465d886 -->
# ChoiceField

Bir hatarda ýazgy, [ChoiceLine](choice-line.md) we onuň saýlawlarynyň sanawyny açýan `▐↓▌` düwmesi: bahasy diňe
üýtgemeýän sanawyň biri bolup bilýän [Field](field.md). Diňe belgilemeden ybarat, üçüsiniň `HorizontalLayout`-y.

![Dialog penjiresinde iki saýlaw meýdany, eýesi "root" we topary "staff"](../../en/widgets/shots/choice-field.svg)

## Belgilemede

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

## Python-da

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

`value` we `choices` setiriň we düwmäniň häsiýetleriniň lakamlarydyr, şonuň üçin çagyryjy hiç haçan içine
girmeýär: `dialog.owner.value`. Lakam öz maksadyna diňe meýdan öz çagalaryny gurandan soň ýetýär, şonuň üçin olary
konstruktoryň açar sözli argumentleri hökmünde däl-de, meýdany döredeniňizden soň beriň.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `label_text` | `""` | Ýazgy, setire fokus berýän bir `~A~` harpy bilen. |
| `label_width` | `12` | Ýazgynyň setirden öň eýeleýän sütünleri. |
| `value` | `""` | Setirdäki tekst: `choices`-iň biri ýa-da oňa berlen başlangyç baha. |
| `choices` | `[]` | Düwmäniň açýan sanawy. |
| `key` | `""` | Öz meýdanlaryna başlangyç baha berýän we olary ýygnaýan sahypa üçin, onuň at boýunça redaktirleýän zady. |

Onuň beýikligi bir hatar; aşagynda `height: 1` ýazmaň. Çagalary `caption`, `entry` we `history`.

## Düwmeler

[ChoiceLine](choice-line.md)-yňky ýaly: Tab, Shift+Tab, Esc, Up, Down we Alt+harpdan başga islendik düwme sanawy
açýar, çap edilýän düwme bolsa onda gözleýär. Alt we ýazgynyň harpy klawiaturany setire geçirýär.

## Şeýle hem serediň

- [`ChoiceField` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
