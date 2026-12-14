<!-- source: 1cf80c3f3072 -->
# Dialog

Жақтаумен қоршалған, ортаға қойылған, батырмалар қатары бар және жауап қайтаратын модальды терезе: Turbo Vision-ның
`TDialog`-ы. Осы көрмедегі қалған басқару элементтерінің әрқайсысы әдетте осындай терезенің ішінде тұрады. Диалог
терезесі -- батырмалары бар [Modal](modal.md).

![Файлды жою керек пе деп сұрайтын, Yes және No батырмалары бар диалог терезесі](../../en/widgets/shots/dialog.svg)

## Белгілеуде

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Python-да

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Іске қосу және жауабын оқу

`execute(app)` диалог терезесін көрсетеді және ол жабылғанда жауап қайтарады. Өңдеуіш оны ешқашан күтпейді (await):
ол мұны күтетін тапсырманы іске қосады, әйтпесе кадр циклі тұйыққа тіреледі.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Оның жауабы батырмалар қатарына байланысты; *OK* батырмасы `accept()` не қайтарса, соны жауап етеді:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `title` | `""` | Жоғарғы шеттегі тақырып. |
| `buttons` | `"ok-cancel"` | Қатар: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` немесе `none`. |
| `prompt` | `""` | Батырмалардың үстіндегі бір жол мәтін. |
| `modal_width`, `modal_height` | `50`, `10` | Ол сұрайтын өлшем; терезе ортаға қойылады. |
| `first_focus` | `None` | Пернетақта алдымен баратын басқару элементі. |
| `help_topic` | `""` | Пернетақта осы терезеде тұрғанда F1 көрсететін нәрсе. |
| `closable` | `True` | `[■]` бұрышы сызыла ма және ол терезені жаба ма. |
| `close_on_outside_click` | `False` | Сырттағы шерту оны Esc сияқты болдырмай ма. |
| `buttons_row` | өзінікі | Диалог терезесінің өз батырмалары, Tab ретінде соңғы; өз батырмаларыңызды `buttons: "none"` арқылы тізіңіз. |

| Жауап | Жол |
|---|---|
| `accept()` / `None` | OK / Болдырмау немесе Esc |
| `True` / `False` / `None` | Иә / Жоқ / Болдырмау немесе Esc |

## Пернелер

| Перне | Не істейді |
|---|---|
| Tab, Shift+Tab | Келесі немесе алдыңғы басқару элементі; диалог терезесінің батырмалары соңында келеді |
| Alt+әріп | Жазуында сол әріп `~` арқылы белгіленген басқару элементі |
| Enter | Әдепкі батырма (OK, Иә) |
| Esc | Болдырмау: диалог терезесі `None` деп жауап береді |

## Сондай-ақ қараңыз

- [`Dialog` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
