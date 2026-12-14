<!-- source: 2693d2f09389 -->
# Timer

Har `interval` millisekundda `TimerEvent` chiqaradigan koʻrinmas vidjet: u joylashgan vidjet uni `on_timer` sifatida
ishlaydi. U hech narsa chizmaydi va joy egallamaydi: uni daraxtga qoʻying, u oʻrnatilgan ekan, sanab turadi.

![10 soniyada yopilishini aytayotgan muloqot oynasi, uning matnini taymer yangilab turadi](../../en/widgets/shots/timer.svg)

## Belgilashda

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

Taymer xususiyatni oʻzgartiradi, unga bogʻlangan matn esa ergashadi. Belgilashdagi `on_timer:` qatori har bir
taktda bajariladigan ifodadir; uning oʻrniga metodni koʻrsatish uchun taymerga `id` bering va qoʻlda yozilgan
yarmida `on_<id>_timer` ni yozing.

## Python da

<!-- shot: 42x10 -->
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

`TimerEvent` taymerdan har qanday chiqarilgan hodisa kabi tashqariga qarab tarqaladi, shuning uchun uni `on_timer`
i bor eng yaqin vidjet oladi; hodisa ishlanganini aytish uchun `True` qaytaring. Takt hodisalar navbati orqali
yetkaziladi, shuning uchun ishlovchi tugmanikidek paket ichida ishlaydi, u oʻzgartirgan narsa esa keyingi kadrda
chiziladi.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `interval` | `1000` | Hodisalar orasidagi millisekundlar. `0` yoki undan kam boʻlsa, toʻxtaydi; oʻzgarish sanashni qaytadan boshlaydi. |

| Hodisa | Ishlovchi | Nimani olib keladi |
|---|---|---|
| `TimerEvent` | `on_timer` | Hech narsa. |

U faqat oʻrnatilgan holda sanaydi: jonli daraxtga qoʻshilgan paytdan yoki undan oldin oʻrnatilgan daraxt uchun ilova
ishga tushgan paytdan boshlab, olib tashlanguncha. Uni qaytarib qoʻyish yangi sanashni boshlaydi. Uning soati --
ilovaning `call_every` i; vidjet kerak boʻlmagan takrorlash uchun undan bevosita foydalaning.

## Shuningdek qarang

- [`Timer` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), u ham shu soatda aylanadi
- [Hodisalar, buyruqlar va tugmalar](../05-events-commands-keys.md) -- chiqarilgan hodisa qanday tarqalishi haqida
