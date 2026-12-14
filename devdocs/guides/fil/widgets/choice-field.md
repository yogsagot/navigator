<!-- source: 5cc31465d886 -->
# ChoiceField

Isang caption, isang [ChoiceLine](choice-line.md) at ang button na `▐↓▌` na nagbababa ng mga pagpipilian nito, sa iisang hilera: isang [Field](field.md) na ang value ay maaari lamang maging isa sa isang nakapirming listahan. Markup lamang, isang `HorizontalLayout` ng tatlo.

![Dalawang choice field sa isang dialog box, owner na "root" at group na "staff"](../../en/widgets/shots/choice-field.svg)

## Sa markup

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

## Sa Python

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

Ang `value` at `choices` ay mga alias ng sa linya at ng sa button, kaya hindi kailangang pumasok sa loob ng tumatawag: `dialog.owner.value`. Umaabot lamang ang alias sa target nito kapag nabuo na ng field ang mga child nito, kaya itakda ang mga ito pagkatapos itong likhain, hindi bilang mga keyword argument ng constructor.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `label_text` | `""` | Ang caption, na may isang titik na `~A~` na naglalagay ng focus sa linya. |
| `label_width` | `12` | Ang mga column na kinukuha ng caption bago ang linya. |
| `value` | `""` | Ang teksto sa linya: isa sa `choices`, o ang inilagay dito sa simula. |
| `choices` | `[]` | Ang ibinababa ng button. |
| `key` | `""` | Ang ine-edit nito, ayon sa pangalan, para sa pahinang naglalagay ng simulang value sa mga field nito at kumukolekta ng mga ito. |

Isang hilera ang taas nito; huwag isulat ang `height: 1` sa ilalim nito. Ang mga child ay `caption`, `entry` at `history`.

## Mga key

Gaya ng sa [ChoiceLine](choice-line.md): ibinababa ng bawat key ang listahan maliban sa Tab, Shift+Tab, Esc, Up, Down at Alt+titik, at hinahanap dito ng key na napi-print. Inilalagay ng Alt at ng titik ng caption ang keyboard sa linya.

## Tingnan din

- [`ChoiceField` sa sanggunian ng library](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
