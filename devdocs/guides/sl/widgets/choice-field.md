<!-- source: 5cc31465d886 -->
# ChoiceField

Napis, [ChoiceLine](choice-line.md) in gumb `▐↓▌`, ki spusti njene izbire, v eni vrstici: [Field](field.md), katerega
vrednost je lahko le ena iz stalnega seznama. Samo oznake, `HorizontalLayout` s tremi otroki.

![Dve izbirni polji v pogovornem oknu, lastnik „root“ in skupina „staff“](../../en/widgets/shots/choice-field.svg)

## V oznakah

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

## V Pythonu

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

`value` in `choices` sta vzdevka (alias) vrednosti vrstice in gumba, zato klicatelju ni treba poseči v notranjost:
`dialog.owner.value`. Vzdevek doseže svoj cilj šele, ko polje zgradi svoje otroke, zato ju nastavite po konstrukciji,
ne kot ključna argumenta konstruktorja.

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `label_text` | `""` | Napis z eno črko `~A~`, ki da fokus vrstici. |
| `label_width` | `12` | Stolpci, ki jih napis zasede pred vrstico. |
| `value` | `""` | Besedilo v vrstici: eno od `choices` ali tisto, s čimer je dobila začetno vrednost. |
| `choices` | `[]` | Kar gumb spusti. |
| `key` | `""` | Kaj ureja, po imenu, za stran, ki svojim poljem da začetne vrednosti in jih pobere. |

Visoko je eno vrstico; pod njim ne pišite `height: 1`. Otroci so `caption`, `entry` in `history`.

## Tipke

Kot pri [ChoiceLine](choice-line.md): vsaka tipka razen Tab, Shift+Tab, Esc, Up, Down in Alt+črka spusti seznam,
tipka z znakom pa v njem išče. Alt in črka napisa postavita tipkovnico v vrstico.

## Glejte tudi

- [`ChoiceField` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
