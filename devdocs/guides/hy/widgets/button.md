<!-- source: c05477d6bb32 -->
# Button

Սեղմվող տուփ՝ կենտրոնացված մակագրությամբ և կիսաբլոկային ստվերով. Turbo Vision-ի `TButton` դասը, ինչպես այն նկարում է DOS Navigator-ը։ `►` և `◄` նշանները ցույց են տալիս այն կոճակը, որը կսեղմի Enter-ը։ Սեղմվելիս այն կատարում է իր `command` հրամանը կամ արձակում է սեղմման իրադարձություն։

![Երկխոսության պատուհան՝ դաշտի կողքին Browse կոճակով, OK և Cancel կոճակների վերևում](../../en/widgets/shots/button.svg)

## Նշագրման մեջ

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

Կոճակը երկու տող բարձրություն ունի (դեմքը և ստվերը) և մեկ սյունակով լայն է իր դեմքից։ `on_click:`-ը մեկտողանի մշակիչ է. եթե այդպիսի տող չկա, `id` ունեցող զավակի սեղմումը Python կեսին հասնում է որպես `on_<id>_click`.

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## Python-ում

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

Կոճակը, որը սեղմման իրադարձություն արձակելու փոխարեն հրաման է կատարում, այն ստանում է որպես `command=`. հրամանի դաս կամ նմուշ, որը կատարվում է այնպես, ինչպես ստեղնը կամ մենյուի տարրը կկատարեր։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `text` | `""` | Մակագրությունը՝ մեկ `~A~` հատվածով, որը նշում է կոճակը սեղմող տառը։ |
| `default` | `False` | Արդյոք Enter-ը սեղմում է այս կոճակը երկխոսության պատուհանի ցանկացած տեղից։ Մեկ հատ մեկ երկխոսության պատուհանում։ |
| `command` | `None` | Հրամանի դաս կամ նմուշ, որը կատարվում է սեղմելիս. `None`-ի դեպքում փոխարենը սեղմման իրադարձություն է արձակվում։ |
| `flat` | `False` | Նկարվում է առանց ստվերի, դեմքը լցնում է ամբողջ ուղղանկյունը. փոքր, մեկ տողանի կոճակ տողի կողքին։ |
| `down` | `False` | Արդյոք այն նկարվում է սեղմված. պահված մկնիկի կամ Space-ի տակ։ |

## Իրադարձություններ և ստեղներ

| Իրադարձություն | Երբ |
|---|---|
| `ClickEvent` (`on_click`) | Սեղմվել է Enter-ով, Space-ով, իր Alt+տառով կամ մկնիկով, և `command` չունի |

| Ստեղն | Ինչ է անում |
|---|---|
| Enter, Space | Սեղմել այն. Space-ի դեպքում սեղմումը տեղի է ունենում ստեղնը բաց թողնելիս |
| Alt+տառ | Վերցնել ստեղնաշարը և սեղմել՝ երկխոսության պատուհանի ցանկացած տեղից |
| Left, Up, Right, Down | Ստեղնաշարը տեղափոխել շարքի հարևան կոճակին |

Սեղմումը տեղի է ունենում, երբ մկնիկի կոճակը բաց է թողնվում նրա վրա։ Նրա հուշումը (tooltip) նշում է այն սեղմող ստեղները։

## Տե՛ս նաև

- [`Button` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md), [Իրադարձություններ, հրամաններ և ստեղներ](../05-events-commands-keys.md)
