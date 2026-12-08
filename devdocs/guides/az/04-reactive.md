<!-- source: 6222934c4d1d -->
# Reaktiv qiymətlər

Reaktiv atribut adi atribut kimi görünür, amma onu kimin oxuduğunu yadda saxlayır. Onu dəyişin -- ondan törəyən hər
şey köhnəlir; onu çəkmiş vidcetlər yenidən çəkilir. Bunların hamısı
[`navkit.reactive`](../../reference/navkit/reactive.md) modulundadır.

| Elan | Nədir |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | mənbə: sizin mənimsətdiyiniz qiymət |
| [`computed`](../../reference/navkit/reactive.md#computed) | başqalarından törəyən qiymət; onlar dəyişdikdən sonra oxunanda yenidən hesablanır |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *bir nümunənin* ifadəni izləyən reaktiv atributu |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | girişləri dəyişdikdən sonra yenidən işləyən yan effekt |

## `reactive` və `computed`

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

`__dict__`-i olan istənilən obyekt onları daşıya bilər; [`Widget`](../../reference/navkit/widget.md#widget)
üzərində istənilən reaktiv atributun dəyişməsi yenidən çəkilmə tələb edir. Dəyişkən susmaya görə qiyməti
`factory=` ilə verin: `entries: list = reactive(factory=list)`.

**Yazma annotasiyaya görə yoxlanılır.** `count: int = reactive(0)` `str`-i
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (bir `TypeError`) ilə rədd edir.
Yoxlamanı ötürmək üçün `Any` kimi annotasiya edin və ya heç annotasiya etməyin.

## Kolleksiyalar əvəz olunmalıdır

Dəyişiklik yalnız atributa *başqa* qiymət mənimsədiləndə hiss olunur. Siyahını yerində dəyişib onu geri mənimsətmək
heç nəyi dəyişmir.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Hesablanan qiymət yaza bilməz

Hesablanan qiymət təmizdir (pure): o, istənilən an, hətta çəkmənin ortasında yenidən işlədilə bilər. Onun içindən
reaktiv atributa qiymət mənimsətmək [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) atır. Bunun
üçün effekt istifadə edin.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Bağlamalar

`obj.attr = bind(lambda obj: ...)` bir nümunənin atributunu ifadəni izləməyə məcbur edir. İfadə atributun sahibi
olan obyekti alır; o, tənbəl (lazy) işləyir və yalnız oxuduğu nəsə dəyişəndə yenidən işləyir. Nişanlama dilindəki
xassə ifadələri məhz buna kompilyasiya olunur.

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

- **Canlı bağlamanın üstünə qiymət mənimsətmək istisna atır.** Əvvəlcə `unbind()` edin və ya onu əvəz etmək üçün
  başqa `bind()` mənimsədin.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  və [`peek()`](../../reference/navkit/reactive.md#peek) atributu sətirlə deyil, sinif atributu ilə
  (`Widget.width`) adlandırır.
- Reaktiv olmayan atributa `bind()` sadəcə saxlanılır: heç nə onu izləmir. Bunu onun repr-i,
  `<unassigned binding ...>`, ələ verir.
- Vidcetin özünün dəyişdiyi xassə, məsələn panelin `path`-i, bağlana bilməz: istifadəçi gəzdikcə ona qiymət
  mənimsədilir. Onun əvəzinə başlanğıc qiymət verin.

## Effektlər

Effekt dərhal bir dəfə işləyir (nəyi oxuduğunu belə öyrənir), sonra həmin qiymətlərdən hər hansı biri dəyişdikdən
sonra yenidən işləyir. O, **hadisə paketindən sonra, çəkmədən əvvəl** işləyir, heç vaxt emaledicinin ortasında yox.
O, qiymət mənimsədə, diski axın vasitəsilə oxuya və ya istənilən başqa şey edə bilər.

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

**Effektlərin yeri `mounted()`-dir** -- silinib geri qoyula bilən istənilən vidcet üçün:
[`remove()`](../../reference/navkit/widget.md#widgetremove) bütün alt ağacın effektlərini ləğv edir, geri qoyulan
vidcet isə yenidən ağaca qoşulur. `effect()` tutacaq qaytarır; onun `dispose()` metodu effekti daha tez dayandırır.

Effektin içində qiyməti ondan asılı olmadan oxumaq üçün
[`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) istifadə edin; adətən bu, effektin qiymət
mənimsətmək üzrə olduğu atributdur.

## Tətbiqsiz test etmək

Heç bir dövr işləmirsə, növbədəki effektləri heç nə icra etmir. Modeli birbaşa dəyişən test yoxlamadan əvvəl
[`settle()`](../../reference/navigator/testing.md#settle) çağırır.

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
