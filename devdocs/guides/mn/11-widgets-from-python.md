<!-- source: 5d5c54aadec6 -->
# Python-оос виджет ашиглах

Тэмдэглэгээний хийдэг бүхнийг Python-оор хийж болно: тэмдэглэгээ зөвхөн Python код үүсгэдэг. Энэ хуудсанд виджетийг
кодоор бүтээж, өөрчилж, холбож, хайж олж, фокуслаж, хасах бөгөөд алдаанд хүргэдэг дүрмүүдийг тайлбарлана.

## Бүтээх

[`Widget`](../../reference/navkit/widget.md#widget) бүр геометр болон `parent`-ээ түлхүүр үгт аргумент болгон авна.
Компонент мөн өөрийн зарласан шинж чанар (property) бүрийг авна:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Компонентын тэмдэглэгээний бүтээдэг хүүхэд бүр конструкторын дараа аль хэдийн бэлэн байна: `dialog.ok`,
`dialog.cancel`, `host.entry`.

## Нэмэх ба байрлуулах

`parent.add(child)` (эсвэл конструктор дахь `parent=`) нь виджетийг залгана. Аль хэдийн дэлгэц дээр байгаа виджетэд
нэмбэл тэр даруй байрлаж, залгагдана (mount).

Энгийн `Widget` эцэг нь аль нэг тал нь **холбогдоогүй** бол хүүхдүүдээ өөрийн хэмжээгээр байрлуулна. Хүүхдийг өөрөө
байрлуулахын тулд түүнийг холбоно уу:

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
status = Widget(parent=root)
status.pin_rect(0, 23, 80, 1)                 # this rectangle, kept
backdrop = Widget(parent=root)
backdrop.fill_parent()                        # the parent's whole area, following it
sidebar = Widget(parent=root)
sidebar.pin_edges(left=0, top=1, bottom=1)    # insets, as markup's anchors:
sidebar.width = 20
```

Тэмдэглэгээний компонентын (`Dialog`, `Window`) хүүхдүүд өгсөн утгаа хадгална: компонент хүүхдүүдээ хэзээ ч өөрөө
байрлуулдаггүй.

## Өөрийн виджет, дэлгэцгүй ажиллуулах

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Counter(Widget):
    count: int = reactive(0)

    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface: Surface) -> None:
        surface.draw_text(0, 0, f"Count: {self.count}", self.style, self.width)

    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "+":
            self.count += 1          # a reactive write: the widget repaints
            return True
        return False                 # not ours: let it go on


root = Widget()
counter = Counter(parent=root)
counter.pin_rect(2, 1, 20, 1)
terminal = FakeTerminal(40, 5)
app = Application(root, terminal=terminal)

run_app(app, [
    lambda app: counter.focus(),
    KeyEvent(key="+", char="+"),
    KeyEvent(key="+", char="+"),
])
assert counter.count == 2
assert "Count: 0" in terminal.frames[0]
```

- `on_*` боловсруулагч бүр `async def` байна; синхрон боловсруулагчийг класс үүсгэх үед татгалзана.
- Боловсруулагч үйл явдлыг өөртөө авсан бол True буцаана.
- Хаана ч бичсэн реактив атрибут түүнийг уншсан бүхнийг дахин зурна.

## Шинж чанарыг өөрчлөх

Реактив атрибутад утга оноовол түүнийг уншдаг бүхэн дагана. Хоёр зүйл татгалзагдах эсвэл анзаарагдахгүй:

- **Идэвхтэй холболтын дээр утга оноох нь онцгой тохиолдол үүсгэнэ.** Эхлээд `unbind()` хийнэ үү.
- **Цуглуулгыг өөрчлөхгүй, солих ёстой**, тэгж байж өөрчлөгдсөн гэж тооцогдоно: `w.items = [*w.items, "new"]`,
  хэзээ ч `w.items.append("new")` биш.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, unbind
from navkit.widget import Widget

root = Widget(width=80, height=24)
side = Widget(parent=root)
side.width = bind(lambda w: w.parent.width // 2)     # what markup's `width: parent.width // 2` is
assert side.width == 40
root.width = 100
assert side.width == 50

try:
    side.width = 10
except ReactiveError:
    pass                                             # bound: refused
else:
    raise AssertionError("assigning over a binding should raise")

unbind(side, Widget.width)                           # keep 50, follow nothing
side.width = 10
assert side.width == 10 and not is_bound(side, Widget.width)
```

`unbind()` нь атрибутыг мөрөөр биш, зарласан нэрээр нь (`Widget.width`, `Label.text`) нэрлэнэ.

**Зам тавьдаг** (yielding) холболт нь энгийн оноолтоор татгалзалгүйгээр солигддог анхдагч утга юм. Тэмдэглэгээний
орчуулсан тайлбарууд ийм байдлаар холбогддог тул `text: "O~K~"`-ийн дээр `dialog.ok.text = "~S~ave"` ажилладаг:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Виджетийн харагдах байдлыг `inline_style` эсвэл `merge_style()`-ээр тодорхойлно; түүний `style` нь тооцоолсон утга
бөгөөд түүнд утга оноож болохгүй.

## Эффектүүд `mounted()` дотор байна

[`effect`](../../reference/navkit/reactive.md#effect) нь функцийг одоо ажиллуулж, уншсан зүйл нь өөрчлөгдөх бүрт
дахин ажиллуулна. Виджетийг хасахад түүний эффектүүд устгагддаг тул хасаад буцааж тавьж болох виджет (харилцах цонх
бүр, цонх бүр) тэдгээрийг залгах бүрт ажилладаг
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) дотор зарлана. Реактив графаас гадуурх зүйлийг (таймер,
процесс) [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) дотор чөлөөлнө үү.

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, settle


class Watcher(Widget):
    ticks: int = reactive(0)

    def mounted(self) -> None:
        super().mounted()
        self.seen = []
        effect(self, lambda w: w.seen.append(w.ticks))


root = Widget()
app = Application(root, terminal=FakeTerminal(40, 5))
watcher = Watcher(parent=root)        # mounted: the effect runs once
watcher.ticks = 1
settle()                              # what the loop does between events
assert watcher.seen == [0, 1]

root.remove(watcher)                  # its effects are disposed
watcher.ticks = 2
settle()
assert watcher.seen == [0, 1] and not watcher.is_mounted
```

Ажиллаж буй давталтаас гадна өөрчлөлт хийх ба эффектийн хийснийг унших хооронд `navigator.testing`-ийн `settle()`-г
дуудна уу.

## Виджет хайж олох

Асуулгын хэл байхгүй; мод бол энгийн атрибутууд юм.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Юунд хүрэх | Юу ашиглах |
|---|---|
| тэмдэглэгээний хүүхэд | түүний `id`-г атрибут болгон: `dialog.ok`, `field.entry` |
| мод | `widget.children`, `widget.parent` |
| програм | `widget.application` (залгагдах хүртэл None) |
| гарыг барьж буй зүйл | `app.focused` |
| хамгийн дээрх харилцах цонх эсвэл цэс | `app.modal` |
| цонхнууд | `desktop.windows()`, `desktop.active_window` |
| харилцах цонхны удирдлагын элементүүд | `dialog.controls()` |

`Widget.name` нь загварын хүснэгт дэх `#name` сонгогчийн таарах зүйл юм; энэ нь id биш.

## Фокус

[`focus()`](../../reference/navkit/widget.md#widgetfocus) нь виджетэд гарыг өгч, чадсан эсэхээ хариулна: виджет
`can_focus`-тай, харагдаж буй, идэвхгүй болгоогүй, залгагдсан, хэрэв дээр нь харилцах цонх байвал түүний дотор байх
ёстой. `app.focus_next()` ба `app.focus_next(reverse=True)` нь Tab ба Shift+Tab юм.

**Фокусыг харагдах зүйлийг өөрчилдөг тэр л дуудлагад шилжүүлнэ үү**, эффектээс хэзээ ч биш, учир нь эффект бүхэл
үйл явдлын багцын дараа л ажилладаг:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Харилцах цонх эсвэл цонх аль удирдлагын элемент гарыг эхэлж авахыг тэмдэглэгээнд эсвэл түлхүүр үгт аргумент болгон
`first_focus`-ээр заана.

## Хасах

`parent.remove(child)` нь хүүхэд болон түүний доорх бүхнийг салгаж (unmount), тэдгээрийн `unmounting()`-г ажиллуулж,
эффектүүдийг устгаж, фокус дотор нь байсан бол түүнийг авна. Виджетийг дараа нь дахин нэмж болно.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Цонх ба харилцах цонхыг хаах

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Харилцах цонх эсвэл цонхыг эцгээс нь хэзээ ч гараар хасаж болохгүй: `close()` нь мөн түүнийг хүлээж буй хэнд ч хариу өгч,
дараагийн цонхыг идэвхжүүлдэг.

## Боловсруулагчаас харилцах цонх эхлүүлэх

Харилцах цонхыг await хийдэг боловсруулагч програмыг царцаана: тэр нь харилцах цонхыг зурж, товчнуудыг нь хүргэх
ёстой давталтыг барьж байдаг. Ажлыг `spawn`-аар эхлүүлээд буцна уу:

```python
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Dialog


class Panel(Widget):
    async def on_key(self, event: KeyEvent) -> bool:
        if event.key == "f8":
            self.spawn(self.erase())    # started; the handler returns at once
            return True
        return False

    async def erase(self) -> None:
        answer = await Dialog(title="Erase", prompt="Erase it?", buttons="yes-no").execute(self.application)
        if answer is True:
            ...
```

`spawn` нь ажиллаж буй програм шаарддаг; програмд залгагдаагүй виджет дээр онцгой тохиолдол үүсгэнэ.
