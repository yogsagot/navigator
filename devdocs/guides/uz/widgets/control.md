<!-- source: bb334b16b18d -->
# Control

Muloqot oynasi klaviaturani bera oladigan hamma narsaning asosi: Turbo Vision ning fokus oluvchi koʻrinishi (view).
`Control` -- bu [Widget](widget.md) boʻlib, u oʻchirilmagan boʻlsa fokus oladi, oʻzining `~X~` harfiga javob beradi
va eʼlon qilingan xususiyatlarini konstruktorning kalit soʻzli argumentlari sifatida qabul qiladi. Kutubxonada
yoʻq boshqaruv elementi kerak boʻlsa, undan quyi sinf yarating.

![Control asosida qurilgan miqdor tanlagichi va OK tugmasi bor muloqot oynasi](../../en/widgets/shots/control.svg)

## Belgilashda

Boshqaruv elementining belgilash yarmi u nimani saqlashini eʼlon qiladi; qanday chizilishi va tugmalar nima
qilishi esa qoʻlda yozilgan yarmining ishi (`stepper.nml` yonidagi `stepper.py`):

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

Muloqot oynasiga joylashtirilganda u boshqa har qanday boshqaruv elementi kabi ishlaydi: `text: "~Q~uantity"` va
`value: 3` bilan `Stepper:` yozing, shunda muloqot oynasining Tab tartibi, uning harfi va `disabled` darhol ishlaydi.

## Python da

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

`Stepper(value=3)` ishlashini `take_declared` taʼminlaydi: sinf eʼlon qilgan har bir reaktiv qiymat kalit soʻzli
argument boʻla oladi. Klaviaturani muloqot oynasining birinchi boshqaruv elementi oladi, shuning uchun rasmda stepper
fokusda koʻrsatilgan.

Uslublar jadvali unga sinf nomi, qismlari va holatlari orqali uslub beradi (mavzuning oʻz oʻzgaruvchilari uni
muloqot oynasi koʻrinishida saqlaydi):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## U Widget ga nima qoʻshadi

| Nom | Nima u |
|---|---|
| `accepts_focus` | Sinf atributi: yoqilgan boʻlsa, klaviaturani olarmidi. [Label](label.md) da `False`. |
| `disabled` | Uni Tab tartibidan chiqaradi va kulrang qiladi; u yoki ajdodlaridan biri oʻchirilgan ekan, `inert` rost boʻladi. |
| `can_focus` | `accepts_focus and not inert` ga bogʻlangan: uni oʻqing, qiymat bermang. |
| `key` | U nimani tahrirlashi, nomi bilan: boshqaruv elementlarini shu nom boʻyicha toʻldiradigan va yigʻadigan sahifa uchun. |
| `shortcut` | Hisoblanadigan qiymat: `text` dagi `~harf~`, kichik harfda, yoki `""`. |
| `shortcut_match(letter)` | Harf hozir unga yetib boradimi. |
| `activate(letter)` | Harf nima qiladi: fokuslaydi, agar quyi sinf koʻproq narsa belgilamagan boʻlsa (tugma bosiladi). |
| `on_mouse_click` | Chap tugma bosilganda fokuslaydi va hech narsani oʻziga olmaydi: qayta belgilaganda uni birinchi chaqiring. |

`parse_shortcut("~O~K")` `("OK", 0, "o")` ni beradi; `shortcut_runs` va `draw_caption` sarlavhani harfi ajratilgan
holda bitta chaqiruvda chizadi.

## Shuningdek qarang

- [`Control` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), bayroqchalar va radio tugmalar ortidagi boshqaruv elementi
- [Widget](widget.md) va [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
