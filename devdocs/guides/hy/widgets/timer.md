<!-- source: 2693d2f09389 -->
# Timer

Անտեսանելի վիջեթ, որը յուրաքանչյուր `interval` միլիվայրկյանը մեկ `TimerEvent` է արձակում, որպեսզի այն վիջեթը, որի մեջ նա գտնվում է, մշակի այն որպես `on_timer`։ Այն ոչինչ չի նկարում և տեղ չի զբաղեցնում. դրեք այն ծառի մեջ, և այն կտկտա, քանի դեռ մոնտաժված է։

![Երկխոսության պատուհան, որը հայտնում է, որ կփակվի 10 վայրկյանից, իսկ նրա տեքստը թարմացնում է ժամանակաչափը](../../en/widgets/shots/timer.svg)

## Նշագրման մեջ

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

Ժամանակաչափը փոխում է հատկությունը, և դրան կապված տեքստը հետևում է։ Նշագրման մեջ `on_timer:` տողը հրահանգ է, որը կատարվում է ամեն տկտկոցի ժամանակ. մեթոդ նշելու համար ժամանակաչափին տվեք `id` և ձեռքով գրված կեսում գրեք `on_<id>_timer`։

## Python-ում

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

`TimerEvent`-ը ժամանակաչափից դուրս է գնում ինչպես ցանկացած արձակված իրադարձություն, այնպես որ այն ստանում է `on_timer` ունեցող ամենամոտ վիջեթը. վերադարձրեք `True`՝ ասելու համար, որ այն մշակված է։ Տկտկոցը հասցվում է իրադարձությունների հերթի միջոցով, ուստի մշակիչն աշխատում է խմբաքանակում ստեղնի մշակիչի նման, և այն, ինչ նա փոխում է, նկարվում է հաջորդ կադրում։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `interval` | `1000` | Միլիվայրկյաններ իրադարձությունների միջև։ `0`-ը կամ պակասը կանգնեցնում է այն. փոփոխությունը հաշվարկը նորից է սկսում։ |

| Իրադարձություն | Մշակիչ | Ինչ է կրում |
|---|---|---|
| `TimerEvent` | `on_timer` | Ոչինչ։ |

Այն հաշվում է միայն մոնտաժված լինելու ընթացքում. այն պահից, երբ միանում է կենդանի ծառին, կամ, ավելի վաղ մոնտաժված ծառի դեպքում, հավելվածի մեկնարկից, մինչև հեռացվելը։ Այն հետ դնելը նոր հաշվարկ է սկսում։ Նրա ժամացույցը հավելվածի `call_every`-ն է. օգտագործեք այն ուղղակիորեն այն կրկնության համար, որին վիջեթ պետք չէ։

## Տե՛ս նաև

- [`Timer` գրադարանի տեղեկատուում](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), որը պտտվում է նույն ժամացույցով
- [Իրադարձություններ, հրամաններ և ստեղներ](../05-events-commands-keys.md)՝ այն մասին, թե ինչպես է շարժվում արձակված իրադարձությունը
