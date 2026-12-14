<!-- source: ab11515117ab -->
# CheckBoxes

Бір-біріне тәуелсіз қосу/өшіру жалаушаларының бағаны: Turbo Vision-ның `TCheckBoxes`-і. Оның `value` мәні -- бір сан, әр элементке бір бит, сондықтан үш жалаушаның біріншісі мен соңғысы белгіленсе, мән `0b101` болып оқылады. [RadioButtons](radio-buttons.md) сияқты, бұл да [Cluster](cluster.md).

![Диалог терезесіндегі үш жалауша: біріншісі мен соңғысы белгіленген, ортаңғысы аралас күйде](../../en/widgets/shots/check-boxes.svg)

## Белгілеуде

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Белгілерді Python-нан сан ретінде орнатыңыз: `dialog.options.value = 0b101`.

## Python-да

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Мәнді бит бойынша немесе жазуы бойынша оқыңыз:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` жалаушаны `[?]` түрінде көрсетеді, ол не қосулы, не өшірулі емес: бір диалог терезесі бір-бірімен келіспейтін бірнеше нәрсеге арналған жағдайда. Мұндай бит `value` ішінде өшірулі болады. Басу оны қосулы күйге ауыстырады; `tristate` ішіндегі бит қайтадан `[?]` күйіне орала алады.

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `items` | `[]` | Жазулар, әрқайсысында қалауынша `~A~` әрпі бар. |
| `value` | `0` | Белгіленген жалаушалар, *i* элементі үшін *i* биті. |
| `mixed` | `0` | `[?]` түрінде көрсетілетін жалаушалар. |
| `tristate` | `0` | Басу арқылы `[?]` күйіне қайтарылуы мүмкін жалаушалар. |
| `sel` | `0` | Пернетақта тұрған элемент; оны жылжыту ештеңені белгілемейді. |
| `enable_mask` | `-1` | Өзгертуге болатын элементтер, әрқайсысына бір бит; тазартылған бит элементті сұр етеді. |
| `tooltips` | `[]` | Әр элементтің қалқымалы кеңесі, `items`-пен сәйкес ретпен. |
| `checked` | | Белгіленген элементтердің `~` белгілерінсіз жазулары (тек оқуға арналған). |

`height` сыйғызатыннан көп жолдар келесі бағанда жалғасады. Белгілер қолданбаның `--marks` баптауына (`[X]`, `[■]`...) немесе `look` стиль қасиетіне сай салынады.

## Пернелер

| Перне | Не істейді |
|---|---|
| Up, Down, Home, End | Элементтер арасында жылжиды |
| Left, Right | Бірнеше баған болса, келесі бағанға өтеді |
| Space | Элементті белгілейді немесе белгісін алады |
| Alt+әріп, әріп | Жазуында сол әріп белгіленген элементті белгілейді немесе белгісін алады |

Шерту меңзердің астындағы элементті белгілейді.

## Сондай-ақ қараңыз

- [`CheckBoxes` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
