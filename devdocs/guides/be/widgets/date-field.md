<!-- source: 9a294b3f4fbf -->
# DateField

Подпіс, радок з датай і кнопка `▐↓▌`, якая разгортвае каляндар, каб выбраць з яго дату: [Field](field.md), кнопка
гісторыі якога — [DateButton](date-button.md). Радок — гэта [MaskedLine](masked-line.md) з лічбамі ў тых месцах,
якія задае `date_format`.

![Поле даты са значэннем 15-03-2026 у дыялогу](../../en/widgets/shots/date-field.svg)

## У разметцы

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

У адрозненне ад [Field](field.md), у `DateField` няма ўласнай вышыні: пішыце `height: 1`. `value` — гэта тэкст
радка ў напісанні `date_format`. Задайце пачатковае значэнне з Python (`dialog.due.value = "15-03-2026"`) і чытайце
яго тым жа спосабам; `datetime.datetime.strptime(value, format)` ператварае яго ў дату.

## У Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `label_text` | `""` | Подпіс з адным фрагментам `~A~`. |
| `label_width` | `12` | Колькі слупкоў займае подпіс да пачатку радка. |
| `date_format` | `"%d-%m-%Y"` | Як радок запісвае дату, дырэктывамі `strftime`. |
| `value` | `""` | Тэкст у радку (псеўданім `value` яго `MaskedLine`). |

Яго даччыныя віджэты маюць ідэнтыфікатары: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) і
`picker` ([DateButton](date-button.md)).

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| лічбы | Уводзяцца паверх месцаў, якія задае фармат |
| Up, Down | Змяняюць дату на крок паводле месца пад тэкставым курсорам: дзень або дзесяць, месяц або дзесяць, год аж да тысячы |
| Alt+Down | Разгортвае каляндар |
| Alt+літара | Вылучаная літара подпісу перадае фокус радку |

Крокі пераносяцца так, як у календары: `31-10-2026` плюс дзень — гэта `01-11-2026`.

## Глядзіце таксама

- [`DateField` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
