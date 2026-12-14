<!-- source: 5cc31465d886 -->
# ChoiceField

Antraštė, [ChoiceLine](choice-line.md) ir mygtukas `▐↓▌`, išskleidžiantis jos pasirinkimus, vienoje eilutėje:
[Field](field.md), kurio reikšmė gali būti tik viena iš fiksuoto sąrašo. Vien žymėjimas, trijų elementų
`HorizontalLayout`.

![Du pasirinkimo laukai dialogo lange: savininkas „root“ ir grupė „staff“](../../en/widgets/shots/choice-field.svg)

## Žymėjime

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

## Python kalba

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

`value` ir `choices` yra eilutės ir mygtuko savybių pseudonimai, todėl kviečiančiajam niekada nereikia lįsti vidun:
`dialog.owner.value`. Pseudonimas pasiekia savo tikslą tik tada, kai laukas sukuria savo vaikus, todėl nustatykite
juos sukūrę lauką, o ne kaip konstruktoriaus raktinius argumentus.

## Savybės

| Savybė | Numatytoji reikšmė | Kas tai yra |
|---|---|---|
| `label_text` | `""` | Antraštė su viena `~A~` raide, perkeliančia fokusą į eilutę. |
| `label_width` | `12` | Kiek stulpelių antraštė užima prieš eilutę. |
| `value` | `""` | Eilutės tekstas: vienas iš `choices` arba tai, kuo jis buvo užpildytas iš pradžių. |
| `choices` | `[]` | Ką išskleidžia mygtukas. |
| `key` | `""` | Ką jis redaguoja, pagal pavadinimą, puslapiui, kuris užpildo ir surenka savo laukus. |

Jis yra vienos eilutės aukščio; nerašykite po juo `height: 1`. Vaikai yra `caption`, `entry` ir `history`.

## Klavišai

Kaip [ChoiceLine](choice-line.md): kiekvienas klavišas, išskyrus Tab, Shift+Tab, Esc, Up, Down ir Alt+raidę,
išskleidžia sąrašą, o spausdinamas simbolis jame ieško. Alt ir antraštės raidė perkelia klaviatūrą į eilutę.

## Taip pat žr.

- [`ChoiceField` bibliotekos žinyne](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialogo langai ir valdymo elementai](../09-dialogs-and-controls.md)
