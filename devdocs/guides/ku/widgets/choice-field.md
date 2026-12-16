<!-- source: 5cc31465d886 -->
# ChoiceField

Sernavek, [ChoiceLine](choice-line.md)-ek û bişkojka `▐↓▌` ku hilbijartinên wê dadixe, di rêzekê de: [Field](field.md)-ek
ku nirxa wê tenê dikare yek ji lîsteyeke sabît be. Tenê bi nîşankirinê, `HorizontalLayout`-ek ji sê widgetan.

![Du qadên hilbijartinê di diyalogekê de, xwedî "root" û kom "staff"](../../en/widgets/shots/choice-field.svg)

## Di nîşankirinê de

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

## Di Python-ê de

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

`value` û `choices` nasnavên (alias) yên rêzê û yên bişkojkê ne, ji ber vê yekê bangker qet nakeve hundir:
`dialog.owner.value`. Nasnav tenê piştî ku qadê zarokên xwe ava kirin digihîje armanca xwe, ji ber vê yekê wan piştî
avakirinê bide, ne wek keyword-a constructor-ê.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `label_text` | `""` | Sernav, bi yek tîpa `~A~` ku fokusê dide rêzê. |
| `label_width` | `12` | Stûnên ku sernav berî rêzê digire. |
| `value` | `""` | Nivîsa di rêzê de: yek ji `choices`, an ya ku pê hatiye destpêkirin. |
| `choices` | `[]` | Ya ku bişkojk dadixe. |
| `key` | `""` | Ya ku ew biguherîne, bi navê wê, ji bo rûpelekê ku qadên xwe tije dike û berhev dike. |

Ew yek rêz bilind e; `height: 1` di bin wê de nenivîse. Zarok `caption`, `entry` û `history` in.

## Bişkojk

Wek yên [ChoiceLine](choice-line.md)-ê: her bişkojk ji bilî Tab, Shift+Tab, Esc, Up, Down û Alt+tîp lîsteyê dadixe,
bişkojkeke çapkirî tê de digere. Alt û tîpa sernavê klavyeyê dixin rêzê.

## Binêre jî

- [`ChoiceField` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
