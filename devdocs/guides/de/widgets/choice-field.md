<!-- source: 5cc31465d886 -->
# ChoiceField

Eine Beschriftung, eine [ChoiceLine](choice-line.md) und die Schaltfläche `▐↓▌`, die ihre Auswahl aufklappt, in einer
Zeile: ein [Field](field.md), dessen Wert nur einer aus einer festen Liste sein kann. Reines Markup, ein
`HorizontalLayout` aus dreien.

![Zwei Auswahlfelder in einem Dialog, Besitzer „root“ und Gruppe „staff“](../../en/widgets/shots/choice-field.svg)

## In Markup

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

## In Python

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

`value` und `choices` sind Aliase für die der Zeile und der Schaltfläche, sodass ein Aufrufer nie hineingreift:
`dialog.owner.value`. Ein Alias erreicht sein Ziel erst, wenn das Feld seine Kinder gebaut hat; setzen Sie sie daher
nach dem Erzeugen, nicht als Schlüsselwortargumente des Konstruktors.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `label_text` | `""` | Die Beschriftung, mit einem `~A~`-Buchstaben, der die Zeile fokussiert. |
| `label_width` | `12` | Die Spalten, die die Beschriftung vor der Zeile einnimmt. |
| `value` | `""` | Der Text in der Zeile: einer aus `choices` oder der, mit dem sie vorbelegt wurde. |
| `choices` | `[]` | Was die Schaltfläche aufklappt. |
| `key` | `""` | Was sie bearbeitet, nach Namen, für eine Seite, die ihre Felder vorbelegt und einsammelt. |

Es ist eine Zeile hoch; schreiben Sie kein `height: 1` darunter. Die Kinder sind `caption`, `entry` und `history`.

## Tasten

Wie bei [ChoiceLine](choice-line.md): Jede Taste außer Tab, Shift+Tab, Esc, Up, Down und Alt+Buchstabe klappt die
Liste auf, eine druckbare durchsucht sie. Alt und der Buchstabe der Beschriftung setzen die Tastatur in die Zeile.

## Siehe auch

- [`ChoiceField` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
