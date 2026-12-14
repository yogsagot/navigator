<!-- source: a743ccc0260b -->
# Modal

Жабылғанша бүкіл енгізуді өзінде ұстайтын, бекітілген, ортаға қойылған, жақтаулы терезе: әр [Dialog](dialog.md)-та
болатын жақтау, тақырып және жабу белгішесі, бірақ батырмалары мен жауабы жоқ. Оны бір нәрсені көрсетіп, кодпен
алынатын терезе үшін пайдаланыңыз, мысалы «күте тұрыңыз»; бір нәрсе сұрайтын кез келген терезе үшін `Dialog`
пайдаланыңыз.

![Каталогты оқып жатқанын хабарлайтын модальды терезе](../../en/widgets/shots/modal.svg)

## Белгілеуде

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

Өлшемі `modal_width` пен `modal_height`-қа байланған, ал терезе ортаға қойылады: `width` пен `height`-ты емес,
соларды орнатыңыз, әйтпесе терезе көрсетілгенде бүкіл экранға созылады.

## Python-да

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Модальды терезеде `execute()` жоқ: оны қолданбаның `overlay()`-імен шығарып, `close()`-пен алыңыз. Ол тұрғанда оның
сыртындағы пернелер мен шертулер ешқайда жетпейді, ал ол жабылғанда фокус бұрынғы орнына оралады.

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

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `title` | `""` | Жоғарғы жиектің ортасында, екі жағында бір бос орынмен. |
| `modal_width`, `modal_height` | `50`, `10` | Ол сұрайтын өлшем; ортаға қойылады. |
| `closable` | `True` | `[■]` бұрышы салына ма және оны шерту терезені жаба ма. |
| `first_focus` | `None` | Пернетақта алдымен баратын басқару элементі, немесе Tab ретіндегі біріншісі. |
| `help_topic` | `""` | Пернетақта осы терезенің ішінде тұрғанда F1 не көрсетеді. |

Стиль қасиеттері: `border` (әдепкі бойынша `double`) және `::title` пен `::icon` бөліктері. Модальды терезе көлеңке
түсіреді.

## Пернелер

| Перне | Не істейді |
|---|---|
| Alt+әріп | Жазуы сол әріпті `~` арқылы белгілейтін басқару элементін іске қосады |

Tab пен Esc -- [Dialog](dialog.md)-тікі; жай модальды терезе оларды өз басқару элементтеріне қалдырады.

## Сондай-ақ қараңыз

- [`Modal` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
