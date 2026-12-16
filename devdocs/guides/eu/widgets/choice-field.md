<!-- source: 5cc31465d886 -->
# ChoiceField

Etiketa bat, [ChoiceLine](choice-line.md) bat eta haren aukerak zabaltzen dituen `▐↓▌` botoia, errenkada bakarrean: balioa zerrenda finko bateko bat baino izan ezin duen [Field](field.md) bat. Markaketa hutsa da, hiru widgeteko `HorizontalLayout` bat.

![Bi aukera-eremu elkarrizketa-koadro batean, jabea "root" eta taldea "staff"](../../en/widgets/shots/choice-field.svg)

## Markaketan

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

## Pythonen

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

`value` eta `choices` lerroarenen eta botoiarenen aliasak dira, beraz deitzaileak ez du inoiz barrura jo behar: `dialog.owner.value`. Alias bat bere helburura eremuak bere haurrak eraiki ondoren baino ez da iristen; beraz, ezarri eraiki ondoren, ez eraikitzailearen gako-hitzezko argumentu gisa.

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `label_text` | `""` | Etiketa, lerroari fokua ematen dion `~A~` letra bakarrarekin. |
| `label_width` | `12` | Etiketak lerroaren aurretik hartzen dituen zutabeak. |
| `value` | `""` | Lerroko testua: `choices` zerrendako bat, edo hasieran jarri zitzaiona. |
| `choices` | `[]` | Botoiak zabaltzen duena. |
| `key` | `""` | Zer editatzen duen, izenez, bere eremuak hasieratu eta biltzen dituen orri batentzat. |

Errenkada bakarreko altuera du; ez idatzi `height: 1` haren azpian. Haurrak `caption`, `entry` eta `history` dira.

## Teklak

[ChoiceLine](choice-line.md) widgetarenak bezala: Tab, Shift+Tab, Esc, Up, Down eta Alt+letra ez beste tekla guztiek zerrenda zabaltzen dute, eta inprimagarri batek bertan bilatzen du. Alt-ek eta etiketaren letrak teklatua lerroan jartzen dute.

## Ikusi hauek ere

- [`ChoiceField` liburutegiaren erreferentzian](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Elkarrizketa-koadroak eta kontrolak](../09-dialogs-and-controls.md)
