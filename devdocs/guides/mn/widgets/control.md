<!-- source: bb334b16b18d -->
# Control

Харилцах цонх гарыг өгч болох бүх зүйлийн үндэс: Turbo Vision-ийн фокус авдаг харагдац. `Control` бол
[Widget](widget.md) бөгөөд идэвхгүй болоогүй л бол фокус авдаг, өөрийн `~X~` үсэгт хариулдаг, зарласан шинж
чанаруудаа байгуулагчийн түлхүүр үг болгон авдаг. Санд байхгүй удирдлагын элемент хэрэгтэй бол түүнээс дэд класс
үүсгэнэ үү.

![Control дээр бүтээсэн тоо хэмжээний алхамт тоолуур ба OK товчтой харилцах цонх](../../en/widgets/shots/control.svg)

## Тэмдэглэгээнд

Удирдлагын элементийн тэмдэглэгээний хагас нь юу агуулдгийг зарладаг; хэрхэн зурах, товчнууд юу хийх нь гараар бичсэн
хагасынх (`stepper.nml`-ийн дэргэдэх `stepper.py`):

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

Харилцах цонхонд байрлуулахад энэ нь бусад удирдлагын элементтэй адил: `text: "~Q~uantity"`, `value: 3`-тай
`Stepper:` бичихэд харилцах цонхны Tab дараалал, түүний үсэг ба `disabled` шууд ажиллана.

## Python-д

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

`Stepper(value=3)` ажиллах боломжийг `take_declared` олгодог: класс зарласан реактив утга бүр түлхүүр үг болдог.
Харилцах цонхны эхний удирдлагын элемент гарыг авдаг тул зурагт алхамт тоолуур фокустай харагдана.

Загварын хүснэгт үүнийг классын нэр, хэсгүүд ба төлвүүдээр нь загварчилна (сэдвийн өөрийн хувьсагчид харилцах
цонхны төрхийг хадгална):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Widget-д юу нэмдэг

| Нэр | Юу вэ |
|---|---|
| `accepts_focus` | Классын атрибут: идэвхтэй бол гарыг авах эсэх. [Label](label.md)-ийнх `False`. |
| `disabled` | Үүнийг Tab дарааллаас гаргаж саарал болгоно; энэ эсвэл өвөг нь идэвхгүй байх үед `inert` үнэн. |
| `can_focus` | `accepts_focus and not inert`-д холбогдсон: уншина уу, утга бүү оноо. |
| `key` | Удирдлагын элементүүдээ үүгээр нь утгаар дүүргэж, цуглуулдаг хуудсанд зориулсан, юуг засдаг нь нэрээр. |
| `shortcut` | Тооцоолсон утга: `text`-ийн `~letter~` үсэг жижиг үсгээр, эсвэл `""`. |
| `shortcut_match(letter)` | Тухайн үсэг одоо үүнд хүрэх эсэх. |
| `activate(letter)` | Үсэг юу хийх: дэд класс өөрөөр заагаагүй бол фокуслах (товч дарагдана). |
| `on_mouse_click` | Зүүн товч дарахад фокуслах бөгөөд юуг ч өөртөө авахгүй: дахин тодорхойлсон аргаас эхлээд дуудна уу. |

`parse_shortcut("~O~K")` нь `("OK", 0, "o")` өгнө; `shortcut_runs` ба `draw_caption` нь тодотгосон үсэгтэй бичвэрийг
нэг дуудлагаар зурна.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `Control`](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), сонгох нүд ба радио товчнуудын цаад удирдлагын элемент
- [Widget](widget.md), мөн [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
