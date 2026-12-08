<!-- source: 6222934c4d1d -->
# Reaktiv qiymatlar

Reaktiv atribut oddiy atributga oʻxshaydi, lekin uni kim oʻqiganini eslab qoladi. Uni oʻzgartiring -- undan hosil
qilingan hamma narsa eskiradi; uni chizgan vidjetlar qayta chiziladi. Bularning hammasi
[`navkit.reactive`](../../reference/navkit/reactive.md) da.

| Eʼlon | Nima u |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | manba: siz beradigan qiymat |
| [`computed`](../../reference/navkit/reactive.md#computed) | boshqalardan hosil qilingan qiymat, ular oʻzgargandan keyin oʻqilganda qayta hisoblanadi |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | ifodaga ergashadigan, *bitta nusxaning* reaktiv atributi |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | kirish qiymatlari oʻzgargandan keyin qayta bajariladigan yon taʼsir |

## `reactive` va `computed`

<!-- test -->
```python
from navkit.reactive import computed, reactive


class Selection:
    names: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    @computed
    def current(self) -> str | None:
        return self.names[self.cursor] if self.names else None


selection = Selection()
selection.names = ("a.txt", "b.txt")
selection.cursor = 1
assert selection.current == "b.txt"  # recomputed on read, once
```

`__dict__` i bor har qanday obyekt ularni olib yurishi mumkin; [`Widget`](../../reference/navkit/widget.md#widget)
da har qanday reaktiv atributning oʻzgarishi qayta chizishni soʻraydi. Oʻzgaruvchan standart qiymatni `factory=`
bilan bering: `entries: list = reactive(factory=list)`.

**Yozish annotatsiyaga qarab tekshiriladi.** `count: int = reactive(0)` `str` ni
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (`TypeError`) bilan rad etadi.
Tekshiruvni oʻtkazib yuborish uchun `Any` deb annotatsiya qiling yoki umuman annotatsiya qilmang.

## Kolleksiyalar almashtirilishi shart

Oʻzgarish atributga *boshqa* qiymat berilgandagina seziladi. Roʻyxatni joyida oʻzgartirib, uni qaytadan berish
hech narsani oʻzgartirmaydi.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Hisoblanadigan qiymat yoza olmaydi

Hisoblanadigan qiymat sof: u istalgan paytda, hatto chizish oʻrtasida ham qayta bajarilishi mumkin. Uning ichidan
reaktiv atributga qiymat berish [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) istisnosini
chiqaradi. Buning uchun effektdan foydalaning.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Bogʻlashlar

`obj.attr = bind(lambda obj: ...)` bitta nusxaning atributini ifodaga ergashtiradi. Ifoda atributga egalik
qiladigan obyektni oladi; u dangasa (lazy) bajariladi va faqat u oʻqigan biror narsa oʻzgargandagina qayta
bajariladi. Belgilashdagi xususiyat ifodalari aynan shunga kompilyatsiya qilinadi.

<!-- test -->
```python
from navkit.reactive import ReactiveError, bind, is_bound, reactive, unbind
from navkit.widget import Widget

parent = Widget(width=80, height=25)
child = parent.add(Widget())
child.width = bind(lambda w: w.parent.width // 2)
assert child.width == 40
parent.width = 100
assert child.width == 50

try:
    child.width = 10  # assigning over a live binding raises
except ReactiveError:
    pass

unbind(child, Widget.width)  # keeps the last value; now assignable again
child.width = 10
assert not is_bound(child, Widget.width)
```

- **Jonli bogʻlash ustidan qiymat berish istisno chiqaradi.** Avval `unbind()` qiling yoki uni almashtirish uchun
  boshqa `bind()` bering.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  va [`peek()`](../../reference/navkit/reactive.md#peek) atributni satr bilan emas, sinf atributi bilan
  (`Widget.width`) nomlaydi.
- Reaktiv boʻlmagan atributdagi `bind()` shunchaki saqlanadi: hech narsa ergashmaydi. Uning repr i,
  `<unassigned binding ...>`, buni oshkor qiladi.
- Vidjetning oʻzi boshqaradigan xususiyati, masalan panelning `path` i, bogʻlanishi mumkin emas: unga foydalanuvchi
  harakatlanganda qiymat beriladi. Uning oʻrniga unga boshlangʻich qiymat bering.

## Effektlar

Effekt darhol bir marta bajariladi (shu tarzda u nimani oʻqishini bilib oladi), keyin oʻsha qiymatlardan biri
oʻzgargandan keyin yana bajariladi. U **hodisalar paketidan keyin, chizishdan oldin** bajariladi, hech qachon
ishlovchi oʻrtasida emas. U qiymat berishi, diskni oqim orqali oʻqishi yoki boshqa har qanday ishni qilishi mumkin.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import effect, reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Viewer(Widget):
    path: str = reactive("")
    title: str = reactive("")

    def mounted(self):
        # In mounted(), not __init__: remove() disposes a widget's effects.
        effect(self, Viewer._retitle)

    def _retitle(self):
        self.title = f"View: {self.path or 'nothing'}"

    async def on_key(self, event):
        self.path = "/etc/hosts"
        return True


viewer = Viewer()
run_app(Application(viewer, terminal=FakeTerminal()), [KeyEvent("enter")])
assert viewer.title == "View: /etc/hosts"
```

Olib tashlanib, qaytadan qoʻyilishi mumkin boʻlgan har qanday vidjet uchun **effektlar `mounted()` ga tegishli**:
[`remove()`](../../reference/navkit/widget.md#widgetremove) butun quyi daraxtning effektlarini yoʻq qiladi, qaytadan
qoʻyilgan vidjet esa yana oʻrnatiladi. `effect()` dastak qaytaradi, uning `dispose()` i effektni ertaroq
toʻxtatadi.

Effekt ichida qiymatni unga bogʻlanib qolmasdan oʻqish uchun
[`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) dan foydalaning, odatda bu effekt qiymat bermoqchi
boʻlgan atribut.

## Ilovasiz testlash

Sikl ishlamayotgan boʻlsa, navbatdagi effektlarni hech narsa ishga tushirmaydi. Modelni toʻgʻridan-toʻgʻri
oʻzgartiradigan test tekshirishdan oldin [`settle()`](../../reference/navigator/testing.md#settle) ni chaqiradi.

<!-- test -->
```python
from navkit.reactive import effect, reactive
from navigator.testing import settle


class Model:
    query: str = reactive("")


model = Model()
searches = []
effect(model, lambda m: searches.append(m.query))
model.query = "*.py"
assert searches == [""]  # queued, not run
settle()
assert searches == ["", "*.py"]
```
