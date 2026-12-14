<!-- source: 5cc31465d886 -->
# ChoiceField

Popisek, [ChoiceLine](choice-line.md) a tlačítko `▐↓▌`, které rozbalí jeho volby, v jednom řádku: [Field](field.md),
jehož hodnota smí být jen jednou z pevného seznamu. Jen značkování, `HorizontalLayout` ze tří prvků.

![Dvě pole s volbou v dialogovém okně, vlastník „root“ a skupina „staff“](../../en/widgets/shots/choice-field.svg)

## Ve značkování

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

`value` a `choices` jsou aliasy vlastností řádku a tlačítka, takže volající nikdy nesahá dovnitř:
`dialog.owner.value`. Alias dosáhne svého cíle teprve tehdy, když pole sestaví své potomky, takže je nastavte až po
jeho vytvoření, ne jako klíčové argumenty konstruktoru.

## Vlastnosti

| Vlastnost | Výchozí | Co to je |
|---|---|---|
| `label_text` | `""` | Popisek s jedním písmenem `~A~`, které přesune fokus na řádek. |
| `label_width` | `12` | Sloupce, které popisek zabírá před řádkem. |
| `value` | `""` | Text v řádku: jedna z `choices`, nebo to, čím byl naplněn. |
| `choices` | `[]` | Co tlačítko rozbalí. |
| `key` | `""` | Co upravuje, podle jména, pro stránku, která svá pole plní a sbírá. |

Je jeden řádek vysoké; nepište pod něj `height: 1`. Potomci jsou `caption`, `entry` a `history`.

## Klávesy

Jako u [ChoiceLine](choice-line.md): každá klávesa kromě Tab, Shift+Tab, Esc, Up, Down a Alt+písmeno rozbalí seznam,
tisknutelná v něm hledá. Alt s písmenem popisku přenese klávesnici do řádku.

## Viz také

- [`ChoiceField` v referenční příručce knihovny](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
