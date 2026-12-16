<!-- source: c05477d6bb32 -->
# Button

Қуттии пахшшаванда бо навиштаҷот дар марказ ва сояи нимблокӣ: `TButton`-и Turbo Vision, чунон ки DOS Navigator онро
мекашад. `►` ва `◄` тугмаеро нишон медиҳанд, ки Enter пахш мекунад. Ҳангоми пахш шудан он `command`-и худро дархост
мекунад ё ҳодисаи зер карданро мефиристад.

![Равзанаи гуфтугӯ бо тугмаи Browse дар паҳлӯи майдон, болои OK ва Cancel](../../en/widgets/shots/button.svg)

## Дар нишонагузорӣ

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

Тугма ду сатр баланд аст (рӯи он ва сояаш) ва як сутун аз рӯяш васеътар. `on_click:` коркардкунандаи яксатра аст; агар
чунин сатр набошад, зер кардан дар фарзанде, ки `id` дорад, ба нимаи Python ҳамчун `on_<id>_click` мерасад:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Дар Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

Тугмае, ки ба ҷои фиристодани ҳодисаи зер кардан фармон иҷро мекунад, онро ҳамчун `command=` мегирад: синф ё намунаи
фармон, ки ҳамон тавр дархост мешавад, ки тугмаи клавиатура ё банди меню дархост мекунад.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `text` | `""` | Навиштаҷот, бо як пораи `~A~`, ки ҳарферо нишон медиҳад, ки тугмаро пахш мекунад. |
| `default` | `False` | Оё Enter ин тугмаро аз ҳар ҷои равзанаи гуфтугӯ пахш мекунад. Дар як равзанаи гуфтугӯ танҳо як. |
| `command` | `None` | Синф ё намунаи фармон, ки ҳангоми пахш дархост мешавад; `None` ба ҷояш ҳодисаи зер карданро мефиристад. |
| `flat` | `False` | Бе соя кашида мешавад ва рӯяш тамоми росткунҷаро пур мекунад: тугмаи хурди яксатра дар паҳлӯи сатр. |
| `down` | `False` | Оё пахшшуда кашида мешавад: вақте ки зери муш ё бо Space нигоҳ дошта мешавад. |

## Ҳодисаҳо ва тугмаҳо

| Ҳодиса | Кай |
|---|---|
| `ClickEvent` (`on_click`) | Бо Enter, Space, Alt+ҳарфи он ё зер кардан пахш шуд ва `command` надорад |

| Тугма | Чӣ мекунад |
|---|---|
| Enter, Space | Онро пахш мекунад; Space ҳангоми раҳо шудан зер мекунад |
| Alt+ҳарф | Клавиатураро мегирад ва аз ҳар ҷои равзанаи гуфтугӯ пахш мекунад |
| Left, Up, Right, Down | Клавиатураро ба тугмаи ҳамсояи қатор мебарад |

Зер кардан вақте рух медиҳад, ки тугмаи муш болои он раҳо шавад. Маслиҳати он тугмаҳоеро ном мебарад, ки онро пахш
мекунанд.

## Инчунин нигаред

- [`Button` дар маълумотномаи китобхона](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Равзанаҳои гуфтугӯ ва унсурҳои идоракунӣ](../09-dialogs-and-controls.md), [Ҳодисаҳо, фармонҳо ва тугмаҳо](../05-events-commands-keys.md)
