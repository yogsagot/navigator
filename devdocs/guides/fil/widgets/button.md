<!-- source: c05477d6bb32 -->
# Button

Isang kahong napipindot na may caption sa gitna at aninong kalahating block: ang `TButton` ng Turbo Vision gaya ng pagguhit dito ng DOS Navigator. Minamarkahan ng `►` at `◄` ang button na pipindutin ng Enter. Kapag pinindot, hinihingi nito ang `command` nito, o nag-e-emit ito ng click.

![Isang dialog box na may button na Browse sa tabi ng field, sa itaas ng OK at Cancel](../../en/widgets/shots/button.svg)

## Sa markup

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

Dalawang hilera ang taas ng button (ang mukha nito at ang anino nito) at isang column na mas malapad kaysa sa mukha nito. Ang `on_click:` ay handler na isang linya; kung walang linya, ang click sa isang child na may `id` ay umaabot sa kalahating Python bilang `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Sa Python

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

Ang button na nagpapatakbo ng utos sa halip na mag-emit ng click ay tumatanggap nito bilang `command=`: isang command class o instance, na hinihingi gaya ng paghingi ng isang key o item ng menu.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `text` | `""` | Ang caption, na may isang `~A~` na nagmamarka ng titik na pumipindot dito. |
| `default` | `False` | Kung pinipindot ng Enter ang button na ito mula saanman sa dialog box. Isa bawat dialog box. |
| `command` | `None` | Command class o instance na hihingin kapag pinindot; ang `None` ay nag-e-emit ng click sa halip. |
| `flat` | `False` | Iginuguhit nang walang anino, pinupuno ng mukha ang parihaba: maliit na button na isang hilera sa tabi ng isang linya. |
| `down` | `False` | Kung iginuguhit itong nakapindot: hawak sa ilalim ng mouse o ng Space. |

## Mga event at key

| Event | Kailan |
|---|---|
| `ClickEvent` (`on_click`) | Pinindot ng Enter, Space, ng Alt+titik nito o ng click, at wala itong `command` |

| Key | Ginagawa nito |
|---|---|
| Enter, Space | Pindutin ito; nagki-click ang Space kapag binitawan |
| Alt+letter | Kunin ang keyboard at pindutin, mula saanman sa dialog box |
| Left, Up, Right, Down | Ang keyboard sa katabing button ng hilera |

Dumarating ang click kapag binitawan ang button ng mouse sa ibabaw nito. Pinangangalanan ng tooltip nito ang mga key na pumipindot dito.

## Tingnan din

- [`Button` sa sanggunian ng library](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Mga dialog at control](../09-dialogs-and-controls.md), [Mga event, utos at key](../05-events-commands-keys.md)
