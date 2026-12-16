<!-- source: c05477d6bb32 -->
# Button

Прамавугольнік, які можна націснуць, з подпісам па цэнтры і ценем з паўблокаў: `TButton` з Turbo Vision у тым
выглядзе, у якім яго малюе DOS Navigator. `►` і `◄` пазначаюць кнопку, якую націсне Enter. Націснутая, кнопка
запытвае сваю каманду `command` або адпраўляе пстрычку.

![Дыялог з кнопкай Browse побач з полем, над кнопкамі OK і Cancel](../../en/widgets/shots/button.svg)

## У разметцы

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

Кнопка мае вышыню ў два радкі (яе паверхня і яе цень) і на адзін слупок шырэйшая за сваю паверхню. `on_click:` — гэта
аднарадковы апрацоўшчык; калі такога радка няма, пстрычка па даччыным віджэце з `id` даходзіць да паловы на Python як
`on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## У Python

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

Кнопка, якая замест пстрычкі выконвае каманду, атрымлівае яе як `command=`: клас каманды або яго экзэмпляр, які
запытваецца так, як яго запытала б клавіша або пункт меню.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `text` | `""` | Подпіс, у якім адзін фрагмент `~A~` пазначае літару, што націскае кнопку. |
| `default` | `False` | Ці націскае Enter гэту кнопку з любога месца дыялогу. Адна на дыялог. |
| `command` | `None` | Клас каманды або экзэмпляр, які запытваецца пры націсканні; `None` замест гэтага адпраўляе пстрычку. |
| `flat` | `False` | Малюецца без ценю, паверхня запаўняе ўвесь прамавугольнік: маленькая аднарадковая кнопка побач з радком. |
| `down` | `False` | Ці намалявана яна націснутай: калі яе ўтрымліваюць мышшу або клавішай Space. |

## Падзеі і клавішы

| Падзея | Калі |
|---|---|
| `ClickEvent` (`on_click`) | Націснута клавішай Enter, Space, сваёй Alt+літарай або пстрычкай, і не мае `command` |

| Клавіша | Што яна робіць |
|---|---|
| Enter, Space | Націснуць яе; Space пстрыкае, калі клавішу адпускаюць |
| Alt+літара | Узяць клавіятуру і націснуць, з любога месца дыялогу |
| Left, Up, Right, Down | Клавіятура пераходзіць да суседняй кнопкі ў радзе |

Пстрычка адбываецца, калі кнопку мышы адпускаюць над кнопкай. Яе падказка называе клавішы, якія яе націскаюць.

## Глядзіце таксама

- [`Button` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md), [Падзеі, каманды і клавішы](../05-events-commands-keys.md)
