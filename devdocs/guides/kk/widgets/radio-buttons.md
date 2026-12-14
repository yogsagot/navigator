<!-- source: 6d035ea79436 -->
# RadioButtons

Дәл біреуі ғана таңдалатын нұсқалар бағаны: Turbo Vision-ның `TRadioButtons`. Оның `value` мәні -- таңдалғанының
индексі. Бұл -- [Cluster](cluster.md), [CheckBoxes](check-boxes.md) де солай.

![Диалог терезесіндегі үш ауыстырып-қосқыш, екіншісі таңдалған](../../en/widgets/shots/radio-buttons.svg)

## Белгілеуде

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Python-да

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Жауапты индекс ретінде немесе оның жазуы ретінде оқыңыз:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `items` | `[]` | Жазулар, әрқайсысында міндетті емес `~A~` әрпі бар. |
| `value` | `0` | Таңдалған элементтің индексі. |
| `sel` | `0` | Пернетақта тұрған элемент; мұнда оны жылжыту элементті де таңдайды. |
| `enable_mask` | `-1` | Таңдауға болатын элементтер, әрқайсысына бір бит; тазартылған бит элементті сұр етеді. |
| `tooltips` | `[]` | Әр элементтің қалқымалы кеңесі, `items` ретімен. |
| `choice` | | Таңдалған жазба, `~` белгісінсіз (тек оқу үшін). |

`height` сыйғызатыннан көп жолдар келесі бағанда жалғасады.

## Пернелер

| Перне | Не істейді |
|---|---|
| Up, Down, Home, End | Жылжу және жылжыған элементті таңдау |
| Left, Right | Бірнеше баған болса, келесі баған |
| Space | Элементті таңдау |
| Alt+әріп, әріп | Жазуы сол әріпті белгілейтін элементті таңдау |

Шерту тінтуір меңзерінің астындағы элементті таңдайды.

## Сондай-ақ қараңыз

- [`RadioButtons` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
