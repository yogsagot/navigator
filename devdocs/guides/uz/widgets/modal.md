<!-- source: a743ccc0260b -->
# Modal

Yopilguncha barcha kiritishni ushlab turadigan qatʼiy, markazlashtirilgan, ramkali quti: har bir [Dialog](dialog.md)
dagi ramka, sarlavha va yopish belgisi, lekin tugmalar va javobsiz. Uni biror narsani koʻrsatadigan va kod bilan
olib tashlanadigan quti uchun ishlating, masalan, "iltimos, kuting"; biror narsa soʻraydigan har qanday holat uchun
`Dialog` dan foydalaning.

![Jildni oʻqiyotganini aytayotgan modal quti](../../en/widgets/shots/modal.svg)

## Belgilashda

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Oʻlcham `modal_width` va `modal_height` ga bogʻlangan va quti markazlashtiriladi: `width` va `height` ni emas,
aynan ularni bering, aks holda quti koʻrsatilganda butun ekranga choʻziladi.

## Python da

<!-- shot: 50x10 -->
<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Modalda `execute()` yoʻq: uni ilovaning `overlay()` i bilan chiqaring va `close()` bilan olib tashlang. U turganda
undan tashqaridagi tugmalar va bosishlar hech narsaga yetmaydi, yopilganda esa fokus avvalgi joyiga qaytadi.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `title` | `""` | Yuqori chetda markazda, ikki yonida bittadan boʻsh joy bilan. |
| `modal_width`, `modal_height` | `50`, `10` | U soʻraydigan oʻlcham; u markazlashtiriladi. |
| `closable` | `True` | `[■]` burchagi chiziladimi va unga bosish qutini yopadimi. |
| `first_focus` | `None` | Klaviatura birinchi boʻlib oʻtadigan boshqaruv elementi yoki Tab tartibidagi birinchisi. |
| `help_topic` | `""` | Klaviatura shu yerda turganda F1 nimani koʻrsatadi. |

Uslub xususiyatlari: `border` (standart boʻyicha `double`) va `::title` hamda `::icon` qismlari. Modal soya tashlaydi.

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Alt+harf | Sarlavhasida oʻsha harf `~` bilan belgilangan boshqaruv elementini faollashtiradi |

Tab va Esc -- [Dialog](dialog.md) niki; oddiy modal ularni oʻz boshqaruv elementlariga qoldiradi.

## Shuningdek qarang

- [`Modal` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
