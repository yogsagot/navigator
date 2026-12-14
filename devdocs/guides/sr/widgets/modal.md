<!-- source: a743ccc0260b -->
# Modal

Непомичан, центриран, уоквирен оквир који задржава сав унос док се не затвори: оквир, наслов и иконица за затварање
које има сваки [Dialog](dialog.md), без дугмади и одговора. Користите га за оквир који нешто приказује и који код
уклања, као што је „сачекајте“; за све што нешто пита користите `Dialog`.

![Модални оквир који каже да чита фасциклу](../../en/widgets/shots/modal.svg)

## У означавању

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Величина је везана за `modal_width` и `modal_height`, а оквир је центриран: постављајте њих, никада `width` и
`height`, иначе се оквир при приказивању развуче преко целог екрана.

## У Python-у

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Модални оквир нема `execute()`: прикажите га методом `overlay()` апликације и уклоните га методом `close()`.
Тастери и кликови изван њега не стижу нигде док је приказан, а фокус се враћа тамо где је био када се затвори.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `title` | `""` | Центриран на горњој ивици, са размаком са сваке стране. |
| `modal_width`, `modal_height` | `50`, `10` | Величина коју тражи; центриран је. |
| `closable` | `True` | Да ли се исцртава угао `[■]` и да ли клик на њега затвара оквир. |
| `first_focus` | `None` | Контрола у коју тастатура прво иде, или прва по редоследу тастера Tab. |
| `help_topic` | `""` | Шта F1 приказује док је тастатура овде. |

Својства стила: `border` (подразумевано `double`) и делови `::title` и `::icon`. Модални оквир баца сенку.

## Тастери

| Тастер | Шта ради |
|---|---|
| Alt+слово | Активира контролу чији натпис то слово означава са `~` |

Tab и Esc припадају [Dialog](dialog.md)-у; голи модални оквир их препушта својим контролама.

## Видети такође

- [`Modal` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md)
