<!-- source: 5cc31465d886 -->
# ChoiceField

Подпіс, [ChoiceLine](choice-line.md) і кнопка `▐↓▌`, якая разгортвае варыянты выбару, у адным радку:
[Field](field.md), значэннем якога можа быць толькі адзін з фіксаванага спіса. Толькі разметка — `HorizontalLayout`
з трох віджэтаў.

![Два палі выбару ў дыялогу: уладальнік «root» і група «staff»](../../en/widgets/shots/choice-field.svg)

## У разметцы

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

## У Python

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

`value` і `choices` — псеўданімы адпаведных уласцівасцей радка і кнопкі, таму коду, які іх выклікае, ніколі не трэба
лезці ўнутр: `dialog.owner.value`. Псеўданім дасягае сваёй мэты толькі пасля таго, як поле пабудуе свае даччыныя
віджэты, таму задавайце іх пасля стварэння поля, а не як ключавыя аргументы канструктара.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `label_text` | `""` | Подпіс з адной літарай `~A~`, якая перадае фокус радку. |
| `label_width` | `12` | Колькасць слупкоў, якія подпіс займае перад радком. |
| `value` | `""` | Тэкст у радку: адзін з `choices` або тое, чым яго запоўнілі на пачатку. |
| `choices` | `[]` | Тое, што разгортвае кнопка. |
| `key` | `""` | Што яно рэдагуе, па імені, для старонкі, якая запаўняе і збірае свае палі. |

Яно мае вышыню ў адзін радок; не пішыце пад ім `height: 1`. Яго даччыныя віджэты — `caption`, `entry` і `history`.

## Клавішы

Як у [ChoiceLine](choice-line.md): кожная клавіша, акрамя Tab, Shift+Tab, Esc, Up, Down і Alt+літары, разгортвае
спіс, а клавіша друкаванага сімвала шукае ў ім. Alt і літара подпісу перадаюць клавіятуру радку.

## Глядзіце таксама

- [`ChoiceField` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
