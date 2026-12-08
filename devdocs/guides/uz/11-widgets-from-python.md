<!-- source: 5d5c54aadec6 -->
# Python dan vidjetlar

Belgilash qila oladigan hamma narsani Python da qilish mumkin: belgilash faqat Python kodini generatsiya qiladi. Bu
sahifada vidjetlar kodda quriladi, oʻzgartiriladi, bogʻlanadi, topiladi, fokus oladi va olib tashlanadi, oxirida
esa koʻpincha pand beradigan qoidalar bilan yakunlanadi.

## Qurish

Har bir [`Widget`](../../reference/navkit/widget.md#widget) oʻz geometriyasi va `parent` ni kalit soʻzli argument
sifatida oladi. Komponent bundan tashqari oʻzi eʼlon qilgan har bir xususiyatni ham oladi:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Komponent belgilashi quradigan har bir bola konstruktordan keyin allaqachon mavjud boʻladi: `dialog.ok`,
`dialog.cancel`, `host.entry`.

## Qoʻshish va joylashtirish

`parent.add(child)` (yoki konstruktordagi `parent=`) vidjetni biriktiradi. Ekranda allaqachon turgan vidjetga
qoʻshilgan vidjet darhol joylashtiriladi va oʻrnatiladi (mount).

Oddiy `Widget` ota-vidjet, agar tomonlardan biri **bogʻlangan** boʻlmasa, bolalarini oʻz oʻlchamiga joylashtiradi.
Bolani oʻzingiz joylashtirish uchun uni bogʻlang:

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

Belgilash komponentining (`Dialog`, `Window`) bolalari oʻzlariga berilgan narsani saqlab qoladi: komponent hech
qachon bolalarini joylashtirmaydi.

## Oʻz vidjetingiz, ekransiz ishlatiladi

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

- Har bir `on_*` ishlovchi `async def`; sinxroni sinf yaratilayotganda rad etiladi.
- Ishlovchi hodisani isteʼmol qilgan boʻlsa, True qaytaradi.
- Istalgan joyda yozilgan reaktiv atribut uni oʻqigan hamma narsani qayta chizadi.

## Xususiyatlarni oʻzgartirish

Reaktiv atributga qiymat bering, uni oʻqiydigan hamma narsa unga ergashadi. Ikki narsa rad etiladi yoki eʼtibordan
chetda qoladi:

- **Jonli bogʻlash ustidan qiymat berish istisno chiqaradi.** Avval uni `unbind()` qiling.
- **Toʻplam oʻzgargan deb hisoblanishi uchun uni oʻzgartirish emas, almashtirish kerak**:
  `w.items = [*w.items, "new"]`, hech qachon `w.items.append("new")` emas.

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

`unbind()` atributni satr bilan emas, uning eʼloni bilan nomlaydi (`Widget.width`, `Label.text`).

**Yon beruvchi** (yielding) bogʻlash -- bu oddiy qiymat berish rad etmasdan almashtiradigan sukut qiymati.
Belgilashning tarjima qilingan sarlavhalari shu tarzda bogʻlanadi, shuning uchun `dialog.ok.text = "~S~ave"`
`text: "O~K~"` ustidan ishlaydi:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Vidjetning tashqi koʻrinishi `inline_style` yoki `merge_style()` bilan yoziladi; uning `style` i hisoblanadigan
qiymat va unga qiymat berib boʻlmaydi.

## Effektlar `mounted()` da boʻladi

[`effect`](../../reference/navkit/reactive.md#effect) funksiyani hozir va u oʻqigan narsa oʻzgargan har safar
bajaradi. Vidjetni olib tashlash uning effektlarini yoʻq qiladi, shuning uchun olib tashlanib, qaytarib qoʻyilishi
mumkin boʻlgan vidjet (har bir muloqot oynasi, har bir oyna) ularni har bir biriktirishda ishlaydigan
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) da eʼlon qiladi. Reaktiv grafdan tashqaridagi
narsalarni (taymer, jarayon)
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) da boʻshating.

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

Ishlab turgan sikldan tashqarida, oʻzgarish bilan effekt qilgan ishni oʻqish oraligʻida `navigator.testing` dagi
`settle()` ni chaqiring.

## Vidjetlarni topish

Soʻrovlar tili yoʻq; daraxt -- oddiy atributlar.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Nimaga yetish | Nimadan foydalanish |
|---|---|
| belgilashdagi bola | uning `id` si atribut sifatida: `dialog.ok`, `field.entry` |
| daraxt | `widget.children`, `widget.parent` |
| ilova | `widget.application` (biriktirilguncha None) |
| klaviaturaga ega boʻlgan narsa | `app.focused` |
| eng ustidagi muloqot oynasi yoki menyu | `app.modal` |
| oynalar | `desktop.windows()`, `desktop.active_window` |
| muloqot oynasining boshqaruv elementlari | `dialog.controls()` |

`Widget.name` -- uslublar jadvalidagi `#name` selektori moslashtiradigan narsa; u id emas.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) vidjetga klaviaturani beradi va buni qila olgan-olmaganini
javob qiladi: vidjetda `can_focus` boʻlishi, u koʻrinadigan, oʻchirilmagan, biriktirilgan va, agar eng ustida
muloqot oynasi boʻlsa, uning ichida boʻlishi kerak. `app.focus_next()` va `app.focus_next(reverse=True)` -- bu Tab
va Shift+Tab.

**Fokusni koʻrsatilayotgan narsani oʻzgartiradigan oʻsha chaqiruvning oʻzida koʻchiring**, hech qachon effektdan
emas, chunki effekt faqat butun hodisalar paketidan keyin ishlaydi:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Muloqot oynasi yoki oyna qaysi boshqaruv elementi klaviaturani birinchi olishini belgilashda yoki kalit soʻzli
argument sifatida `first_focus` bilan aytadi.

## Olib tashlash

`parent.remove(child)` bolani va uning ostidagi hamma narsani olib tashlaydi (unmount), ularning `unmounting()` ini
ishga tushiradi, effektlarini yoʻq qiladi va fokus ichida boʻlsa, uni tushiradi. Vidjetni keyinroq yana qoʻshish
mumkin.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Oynalar va muloqot oynalarini yopish

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Muloqot oynasini yoki oynani hech qachon ota-vidjetidan qoʻlda olib tashlamang: `close()` uni kutayotgan narsaga
javob ham beradi va keyingi oynani faollashtiradi.

## Ishlovchilardan muloqot oynalarini ishga tushirish

Muloqot oynasini kutadigan ishlovchi dasturni muzlatib qoʻyadi: u muloqot oynasini chizishi va unga tugmalarni
yetkazishi kerak boʻlgan siklni ushlab turadi. Ishni `spawn` bilan boshlang va qayting:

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

`spawn` ga ishlab turgan ilova kerak; ilovaga biriktirilmagan vidjetda u istisno chiqaradi.
