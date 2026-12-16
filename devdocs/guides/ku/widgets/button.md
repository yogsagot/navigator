<!-- source: c05477d6bb32 -->
# Button

Qutiyeke ku tê pêl kirin, bi sernaveke li navendê û siyeke nîv-blokî: `TButton`-a Turbo Vision-ê, wek ku DOS Navigator
wê xêz dike. `►` û `◄` wê bişkojkê nîşan didin ku Enter dê pêl bike. Gava tê pêl kirin, `command`-a xwe dixwaze, an
tikandinekê dişîne (emit).

![Diyalogek bi bişkojka Browse li kêleka qadekê, li ser OK û Cancel](../../en/widgets/shots/button.svg)

## Di nîşankirinê de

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

Bişkojkek du rêz bilind e (rûyê wê û siya wê) û stûnekê ji rûyê xwe firehtir e. `on_click:` handler-eke (destgirê
bûyeran) yek-rêzî ye; bê rêzê, tikandina li ser zarokekî bi `id` wek `on_<id>_click` digihîje nîvê Python-ê:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Di Python-ê de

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

Bişkojka ku li şûna şandina tikandinê fermanekê dixebitîne, wê wek `command=` digire: class-ek an mînakeke fermanê,
ku tê xwestin wek ku bişkojkeke klavyeyê an hêmaneke menuyê dê bixwaze.

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `text` | `""` | Sernav, bi yek rêza `~A~` ku tîpa pêlkirinê nîşan dide. |
| `default` | `False` | Gelo Enter vê bişkojkê ji her derê diyalogê pêl dike. Yek di diyalogekê de. |
| `command` | `None` | Class-ek an mînakeke fermanê ku gava tê pêl kirin tê xwestin; `None` li şûna wê tikandinekê dişîne. |
| `flat` | `False` | Bê siyê tê xêz kirin, rû çargoşeyê tije dike: bişkojkeke biçûk a yek-rêzî li kêleka rêzekê. |
| `down` | `False` | Gelo pêlkirî tê xêz kirin: di bin mişkê de an di bin Space de tê girtin. |

## Bûyer û bişkojk

| Bûyer | Kengî |
|---|---|
| `ClickEvent` (`on_click`) | Bi Enter, Space, Alt+tîpa wê an tikandinekê tê pêl kirin, û `command`-a wê tune ye |

| Bişkojk | Çi dike |
|---|---|
| Enter, Space | Wê pêl dike; Space gava tê berdan ditikîne |
| Alt+tîp | Klavyeyê digire û pêl dike, ji her derê diyalogê |
| Left, Up, Right, Down | Klavyeyê dide bişkojka cîran a rêzê |

Tikandin tê gava bişkojka mişkê li ser wê tê berdan. Şîreta wê bişkojkên ku wê pêl dikin nav dike.

## Binêre jî

- [`Button` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md), [Bûyer, ferman û bişkojk](../05-events-commands-keys.md)
