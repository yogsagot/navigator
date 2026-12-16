<!-- source: 2693d2f09389 -->
# Timer

Виҷети ноаён, ки ҳар `interval` миллисония `TimerEvent` мебарорад, то он чи ки дар он ҷойгир аст, онро ҳамчун
`on_timer` коркард кунад. Он ҳеҷ чиз намекашад ва ҷой намегирад: онро ба дарахт гузоред, ва то даме ки васл аст, тик
мезанад.

![Равзанаи гуфтугӯ, ки мегӯяд пас аз 10 сония пӯшида мешавад; матнашро таймер нав мекунад](../../en/widgets/shots/timer.svg)

## Дар нишонагузорӣ

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

Таймер хосиятро тағйир медиҳад, ва матне, ки ба он пайваст аст, аз паи он меравад. Сатри `on_timer:` дар нишонагузорӣ
дастурест, ки дар ҳар тик иҷро мешавад; барои ба ҷояш ном бурдани метод ба таймер `id` диҳед ва дар нимаи дастнавис
`on_<id>_timer` нависед.

## Дар Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

`TimerEvent` мисли ҳар ҳодисаи фиристодашуда аз таймер ба берун меравад, бинобар ин наздиктарин виҷете, ки `on_timer`
дорад, онро мегирад; барои гуфтани он ки коркард шуд, `True` баргардонед. Тик тавассути навбати ҳодисаҳо расонида
мешавад, бинобар ин коркардкунанда мисли коркардкунандаи тугма дар даста иҷро мешавад, ва он чи тағйир медиҳад, дар
кадри навбатӣ кашида мешавад.

## Хосиятҳо

| Хосият | Пешфарз | Чист |
|---|---|---|
| `interval` | `1000` | Миллисонияҳо байни ҳодисаҳо. `0` ё камтар онро бозмедорад; тағйир додан ҳисобро аз нав оғоз мекунад. |

| Ҳодиса | Коркардкунанда | Чӣ мебарад |
|---|---|---|
| `TimerEvent` | `on_timer` | Ҳеҷ чиз. |

Он танҳо то даме ки васл аст, ҳисоб мекунад: аз лаҳзае, ки ба дарахти зинда ҳамроҳ мешавад, ё барои дарахте, ки пештар
васл шуда буд, аз оғози барнома, то даме ки бардошта шавад. Баргардонидани он ҳисобро аз нав оғоз мекунад. Соати он
`call_every`-и барнома аст; барои такроре, ки ба виҷет ниёз надорад, онро бевосита истифода баред.

## Инчунин нигаред

- [`Timer` дар маълумотномаи китобхона](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), ки бо ҳамин соат мечархад
- [Ҳодисаҳо, фармонҳо ва тугмаҳо](../05-events-commands-keys.md) дар бораи он ки ҳодисаи фиристодашуда чӣ тавр ҳаракат мекунад
