<!-- source: b17231b80132 -->
# Label

Жанындағы басқару элементіне тиесілі жазу: Turbo Vision-ның `TLabel`-і. Оның белгіленген әрпі немесе оны шерту
пернетақтаны `link` атаған басқару элементіне береді, ал сол элементте пернетақта тұрғанда жазу жарқырап тұрады.

![Диалог терезесіндегі екі енгізу жолының жанындағы екі жазу](../../en/widgets/shots/label.svg)

## Белгілеуде

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` сол құжаттағы `id`-ні алады. Жазу мен оның жолы қатар тұруы жиі кездесетіні сонша, оның жеке виджеті бар:
[Field](field.md).

## Python-да

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `text` | `""` | Жазу, оған жеткізетін әріпті белгілейтін бір `~A~` бөлігімен. |
| `align` | `"left"` | `left`, `center` немесе `right`. |
| `link` | `None` | Бұл жазу тиесілі басқару элементі; белгілеуде -- сол құжаттағы `id`. |

## Пернелер

| Перне | Не істейді |
|---|---|
| Alt+әріп | Пернетақтаны байланысты басқару элементіне береді, әріп -- `~` белгілегені |

Жазуды шерту де соны істейді. Жазудың өзі пернетақтаны ешқашан алмайды.

## Сондай-ақ қараңыз

- [`Label` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
