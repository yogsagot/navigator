<!-- source: c05477d6bb32 -->
# Button

Копче што се притиска, со центриран натпис и сенка од полублокови: `TButton` на Turbo Vision, како што го црта DOS
Navigator. `►` и `◄` го означуваат копчето што би го притиснал Enter. Кога ќе се притисне, ја бара својата `command`
или емитува клик.

![Дијалог со копче Browse покрај поле, над OK и Cancel](../../en/widgets/shots/button.svg)

## Во јазикот за означување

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

Копчето е високо два реда (неговото лице и неговата сенка) и за една колона пошироко од лицето. `on_click:` е ракувач
во еден ред; без таков ред, клик на дете со `id` стигнува до половината на Python како `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Во Python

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

Копчето што извршува команда наместо да емитува клик ја прима како `command=`: класа или инстанца на команда,
побарана онака како што би ја побарал тастер или ставка од менито.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `text` | `""` | Натписот, со една низа `~A~` што ја означува буквата со која се притиска. |
| `default` | `False` | Дали Enter го притиска ова копче од каде било во дијалогот. Едно по дијалог. |
| `command` | `None` | Класа или инстанца на команда што се бара при притискање; `None` наместо тоа емитува клик. |
| `flat` | `False` | Се црта без сенка, а лицето го пополнува правоаголникот: мало копче од еден ред покрај линија. |
| `down` | `False` | Дали се црта притиснато: додека се држи под глушецот или под Space. |

## Настани и тастери

| Настан | Кога |
|---|---|
| `ClickEvent` (`on_click`) | Кога е притиснато со Enter, Space, неговата Alt+буква или клик, а нема `command` |

| Тастер | Што прави |
|---|---|
| Enter, Space | Го притиска; Space кликнува кога ќе се пушти |
| Alt+буква | Ја зема тастатурата и притиска, од каде било во дијалогот |
| Left, Up, Right, Down | Ја префрла тастатурата на соседното копче во редот |

Кликот доаѓа кога копчето на глушецот ќе се пушти над него. Неговиот совет (tooltip) ги именува тастерите што го
притискаат.

## Видете исто така

- [`Button` во референцата за библиотеката](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md), [Настани, команди и тастери](../05-events-commands-keys.md)
