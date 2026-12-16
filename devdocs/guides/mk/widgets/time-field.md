<!-- source: 2238d4e7a151 -->
# TimeField

Натпис, линија што содржи време и копчето `▐↓▌` што спушта бројчаник на часовник од кој се избира: [Field](field.md)
чиешто копче за историја е [TimeButton](time-button.md). Линијата е [MaskedLine](masked-line.md) со цифри на
местата што ги дава `time_format`.

![Поле за време што содржи 09:30:00 во дијалог](../../en/widgets/shots/time-field.svg)

## Во јазикот за означување

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Како и [DateField](date-field.md), `TimeField` нема своја висина: напишете `height: 1`. `value` е текстот на
линијата во записот на `time_format`; поставете го откако полето ќе се изгради.

Формат од 12 часа (`%I:%M %p`) се чита и пишува со `am`/`pm`; формат без `%S` ги изоставува секундите и од
бројчаникот.

## Во Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `label_text` | `""` | Натписот, со една низа `~A~`. |
| `label_width` | `12` | Колку колони зазема натписот пред да почне линијата. |
| `time_format` | `"%H:%M:%S"` | Како линијата запишува време, во директивите на `strftime`. |
| `value` | `""` | Текстот во линијата (алијас на `value` на нејзиниот `MaskedLine`). |

Неговите деца имаат идентификатори: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) и
`picker` ([TimeButton](time-button.md)).

## Тастери

| Тастер | Што прави |
|---|---|
| цифри | Се пишуваат врз местата што ги дава форматот |
| Up, Down | Го менуваат времето за местото под курсорот за текст, вртејќи се наоколу во денот |
| Alt+Down | Го спушта бројчаникот на часовникот |
| Alt+буква | Означената буква на натписот го поставува фокусот на линијата |

Чекорењето пренесува како што пренесува часовник: `23:59:30` и една минута е `00:00:30`.

## Видете исто така

- [`TimeField` во референцата за библиотеката](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
