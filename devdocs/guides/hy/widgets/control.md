<!-- source: bb334b16b18d -->
# Control

Այն ամենի հիմքը, ինչի մեջ երկխոսության պատուհանը կարող է տեղափոխել ստեղնաշարը՝ Turbo Vision-ի ֆոկուս ընդունող տեսքը (view)։ `Control`-ը [Widget](widget.md) է, որը ֆոկուս է ընդունում, եթե անջատված չէ, արձագանքում է իր `~X~` տառին և իր հայտարարված հատկություններն ընդունում է որպես կոնստրուկտորի անվանված արգումենտներ։ Ժառանգեք դրանից այն կառավարման տարրի համար, որը գրադարանում չկա։

![Երկխոսության պատուհան՝ Control-ի վրա կառուցված քանակի փոփոխիչով և OK կոճակով](../../en/widgets/shots/control.svg)

## Նշագրման մեջ

Կառավարման տարրի նշագրման կեսը հայտարարում է, թե ինչ է այն պահում, իսկ թե ինչպես է այն նկարվում և ինչ են անում ստեղները՝ ձեռքով գրված կեսի գործն է (`stepper.py`՝ `stepper.nml`-ի կողքին)։

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Երկխոսության պատուհանում տեղադրված՝ այն նման է ցանկացած կառավարման տարրի. `Stepper:`՝ `text: "~Q~uantity"`-ով և `value: 3`-ով, և երկխոսության պատուհանի Tab-ով անցման կարգը, նրա տառը և `disabled`-ը միանգամից աշխատում են։

## Python-ում

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` մեթոդն է, որ թույլ է տալիս `Stepper(value=3)` գրառմանն աշխատել. դասի հայտարարած յուրաքանչյուր ռեակտիվ արժեք կոնստրուկտորի անվանված արգումենտ է։ Ստեղնաշարը ստանում է երկխոսության պատուհանի առաջին կառավարման տարրը, ուստի նկարում փոփոխիչը ֆոկուսում է։

Ոճերի աղյուսակը այն ոճավորում է ըստ դասի անվան, մասերի և վիճակների (թեմայի սեփական փոփոխականները այն պահում են երկխոսության պատուհանի տեսքով).

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Ինչ է ավելացնում Widget-ին

| Անուն | Ինչ է այն |
|---|---|
| `accepts_focus` | Դասի ատրիբուտ. արդյոք այն կընդուներ ստեղնաշարը, եթե միացված լիներ։ [Label](label.md)-ի համար՝ `False`։ |
| `disabled` | Հանում է այն Tab-ով անցման կարգից և մոխրագույն դարձնում. `inert`-ը ճշմարիտ է, քանի դեռ այն կամ իր նախնիներից մեկն անջատված է։ |
| `can_focus` | Կապված է `accepts_focus and not inert`-ին. կարդացեք այն, մի վերագրեք։ |
| `key` | Թե ինչ է այն խմբագրում՝ անունով, այն էջի համար, որը դրանով է սկզբնավորում և հավաքում իր կառավարման տարրերը։ |
| `shortcut` | Հաշվարկվող արժեք. իր `text`-ի `~letter~`-ը՝ փոքրատառով, կամ `""`։ |
| `shortcut_match(letter)` | Արդյոք տառը հիմա հասնում է դրան։ |
| `activate(letter)` | Ինչ է անում տառը. ֆոկուս է տալիս, եթե ենթադասն ավելին չի ասում (կոճակը սեղմվում է)։ |
| `on_mouse_click` | Ֆոկուս է տալիս ձախ սեղմման դեպքում և ոչինչ իրեն չի վերցնում. վերասահմանումից կանչեք այն առաջինը։ |

`parse_shortcut("~O~K")`-ը տալիս է `("OK", 0, "o")`. `shortcut_runs`-ը և `draw_caption`-ը մեկ կանչով նկարում են մակագրությունը՝ իր տառն ընդգծված։

## Տե՛ս նաև

- [`Control` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md)՝ նշատուփերի և ռադիո կոճակների հետևում կանգնած կառավարման տարրը
- [Widget](widget.md), և [Երկխոսության պատուհաններ](../09-dialogs-and-controls.md)
