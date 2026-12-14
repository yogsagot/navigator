<!-- source: c05477d6bb32 -->
# Button

Оквир који се притиска, са центрираним натписом и сенком од полублокова: Turbo Vision-ов `TButton` онако како га
DOS Navigator црта. `►` и `◄` означавају дугме које би Enter притиснуо. Када је притиснуто, оно тражи своју
`command` или емитује клик.

![Дијалог са дугметом Browse поред поља, изнад дугмади OK и Cancel](../../en/widgets/shots/button.svg)

## У означавању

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

Дугме је високо два реда (своје лице и своју сенку) и за једну колону шире од свог лица. `on_click:` је руковалац
од једног реда; без тог реда клик на дете које има `id` стиже у Python половину као `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## У Python-у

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

Дугме које уместо емитовања клика покреће наредбу добија је као `command=`: класу или инстанцу наредбе, која се
тражи онако како би је тражио тастер или ставка менија.

## Својства

| Својство | Подразумевано | Шта је |
|---|---|---|
| `text` | `""` | Натпис, са једним низом `~A~` који означава слово које га притиска. |
| `default` | `False` | Да ли Enter притиска ово дугме са било ког места у дијалогу. Једно по дијалогу. |
| `command` | `None` | Класа или инстанца наредбе која се тражи при притиску; `None` уместо тога емитује клик. |
| `flat` | `False` | Црта се без сенке, а лице испуњава правоугаоник: мало дугме од једног реда поред реда за унос. |
| `down` | `False` | Да ли се црта притиснуто: док га држи миш или Space. |

## Догађаји и тастери

| Догађај | Када |
|---|---|
| `ClickEvent` (`on_click`) | Притиснуто тастером Enter, Space, својим Alt+слово или кликом, а нема `command` |

| Тастер | Шта ради |
|---|---|
| Enter, Space | Притиска га; Space кликће када се пусти |
| Alt+слово | Узима тастатуру и притиска, са било ког места у дијалогу |
| Left, Up, Right, Down | Тастатура прелази на суседно дугме у реду |

Клик стиже када се тастер миша отпусти изнад дугмета. Његов савет наводи тастере који га притискају.

## Видети такође

- [`Button` у референтном приручнику библиотеке](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Дијалози и контроле](../09-dialogs-and-controls.md), [Догађаји, наредбе и тастери](../05-events-commands-keys.md)
