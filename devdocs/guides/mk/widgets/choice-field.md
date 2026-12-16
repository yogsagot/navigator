<!-- source: 5cc31465d886 -->
# ChoiceField

Натпис, [ChoiceLine](choice-line.md) и копчето `▐↓▌` што ги спушта нејзините избори, во еден ред: [Field](field.md)
чија вредност може да биде само една од фиксна листа. Напишано е само во јазикот за
означување: `HorizontalLayout` од три дела.

![Две полиња со избор во дијалог, сопственик „root“ и група „staff“](../../en/widgets/shots/choice-field.svg)

## Во јазикот за означување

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

## Во Python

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

`value` и `choices` се алијаси на својствата на линијата и на копчето, па повикувачот никогаш не посега внатре:
`dialog.owner.value`. Алијасот стигнува до својата цел дури откако полето ќе ги изгради своите деца, па поставете ги
по конструирањето, а не како клучни зборови на конструкторот.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `label_text` | `""` | Натписот, со една буква `~A~` што ја фокусира линијата. |
| `label_width` | `12` | Колоните што натписот ги зафаќа пред линијата. |
| `value` | `""` | Текстот во линијата: еден од `choices`, или она со што била пополнета на почетокот. |
| `choices` | `[]` | Она што го спушта копчето. |
| `key` | `""` | Она што го уредува, по име, за страница што ги пополнува и собира своите полиња. |

Високо е еден ред; не пишувајте `height: 1` под него. Децата се `caption`, `entry` и `history`.

## Тастери

Како кај [ChoiceLine](choice-line.md): секој тастер освен Tab, Shift+Tab, Esc, Up, Down и Alt+буква ја спушта
листата, а тастер со знак за печатење пребарува во неа. Alt и буквата од натписот ја ставаат тастатурата во линијата.

## Видете исто така

- [`ChoiceField` во референцата за библиотеката](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
