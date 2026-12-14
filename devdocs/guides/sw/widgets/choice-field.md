<!-- source: 5cc31465d886 -->
# ChoiceField

Maelezo, [ChoiceLine](choice-line.md) na kitufe `▐↓▌` kinachokunjua machaguo yake, katika mstari mmoja: [Field](field.md) ambayo thamani yake inaweza kuwa moja tu ya orodha isiyobadilika. Ni markup peke yake, `HorizontalLayout` ya vitu vitatu.

![Sehemu mbili za machaguo katika kisanduku cha mazungumzo, mmiliki "root" na kikundi "staff"](../../en/widgets/shots/choice-field.svg)

## Katika markup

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

## Katika Python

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

`value` na `choices` ni majina mbadala (alias) ya zile za mstari na za kitufe, hivyo mpigaji hafikii ndani kamwe: `dialog.owner.value`. Jina mbadala hufikia lengo lake tu baada ya sehemu kujenga watoto wake, kwa hiyo ziweke baada ya kuiunda, si kama hoja za neno kuu za kiunda (constructor keyword).

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `label_text` | `""` | Maelezo, yenye herufi moja `~A~` inayoweka lengo kwenye mstari. |
| `label_width` | `12` | Safu ambazo maelezo huchukua kabla ya mstari. |
| `value` | `""` | Maandishi katika mstari: mojawapo ya `choices`, au kile ilichopewa kama thamani ya kuanzia. |
| `choices` | `[]` | Kile kitufe hukunjua. |
| `key` | `""` | Kile inachohariri, kwa jina, kwa ukurasa unaozipa sehemu zake thamani za kuanzia na kuzikusanya. |

Ina urefu wa mstari mmoja; usiandike `height: 1` chini yake. Watoto ni `caption`, `entry` na `history`.

## Vitufe

Kama vya [ChoiceLine](choice-line.md): kila kitufe isipokuwa Tab, Shift+Tab, Esc, Up, Down na Alt+herufi hukunjua orodha, na kitufe cha herufi inayochapishwa huitafuta. Alt na herufi ya maelezo huweka kibodi kwenye mstari.

## Tazama pia

- [`ChoiceField` katika marejeo ya maktaba](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Visanduku vya mazungumzo na vidhibiti](../09-dialogs-and-controls.md)
