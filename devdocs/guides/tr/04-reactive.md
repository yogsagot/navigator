<!-- source: 6222934c4d1d -->
# Reaktif değerler

Reaktif bir öznitelik düz bir özniteliğe benzer, ama onu kimin okuduğunu hatırlar. Onu değiştirin, ondan türetilen
her şey eskimiş olur; onu çizmiş olan widget'lar yeniden çizilir. Bunların tümü
[`navkit.reactive`](../../reference/navkit/reactive.md) modülündedir.

| Bildirim | Nedir |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | bir kaynak: atadığınız bir değer |
| [`computed`](../../reference/navkit/reactive.md#computed) | başkalarından türetilen, onlar değiştikten sonra okunduğunda yeniden hesaplanan bir değer |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *tek bir örneğin* bir ifadeyi izleyen reaktif özniteliği |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | girdileri değiştikten sonra yeniden çalıştırılan bir yan etki |

## `reactive` ve `computed`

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

`__dict__` sahibi her nesne bunları taşıyabilir; bir [`Widget`](../../reference/navkit/widget.md#widget) üzerinde,
herhangi bir reaktif özniteliğin değişmesi yeniden çizim ister. Değiştirilebilir bir varsayılanı `factory=` ile
verin: `entries: list = reactive(factory=list)`.

**Bir yazma, tür ek açıklamasına göre denetlenir.** `count: int = reactive(0)` bir `str` değerini
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (bir `TypeError`) ile reddeder.
Denetimi atlamak için `Any` olarak işaretleyin ya da hiç işaretlemeyin.

## Koleksiyonların yerine yenisi konmalı

Bir değişiklik, özniteliğe *farklı* bir değer atandığında fark edilir. Bir listeyi yerinde değiştirip geri atamak
hiçbir şeyi değiştirmez.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Hesaplanan bir değer yazamaz

Hesaplanan bir değer saftır: herhangi bir anda, hatta bir çizimin ortasında yeniden çalıştırılabilir. Onun içinden
bir reaktif özniteliğe değer atamak [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) fırlatır.
Bunun için bir efekt kullanın.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Bağlamalar

`obj.attr = bind(lambda obj: ...)` tek bir örneğin özniteliğinin bir ifadeyi izlemesini sağlar. İfade, özniteliğin
sahibi olan nesneyi alır; tembel çalışır ve yalnızca okuduğu bir şey değiştiğinde yeniden çalışır. İşaretleme
dilindeki özellik ifadeleri buna derlenir.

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

- **Canlı bir bağlamanın üzerine değer atamak istisna fırlatır.** Önce `unbind()` çağırın ya da onu değiştirmek
  için başka bir `bind()` atayın.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  ve [`peek()`](../../reference/navkit/reactive.md#peek) özniteliği bir dizgiyle değil, sınıf özniteliğiyle
  (`Widget.width`) adlandırır.
- Reaktif olmayan bir öznitelik üzerindeki `bind()` yalnızca saklanır: hiçbir şey onu izlemez. Bunu temsili,
  `<unassigned binding ...>`, ele verir.
- Widget'ın kendisinin gezindiği bir widget özelliği, örneğin bir panelin `path` özelliği, bağlanamaz: kullanıcı
  hareket ettikçe ona değer atanır. Bunun yerine ona bir başlangıç değeri verin.

## Efektler

Bir efekt hemen bir kez çalışır (neleri okuduğunu böyle öğrenir), sonra bu değerlerden herhangi biri değiştikten
sonra yeniden çalışır. **Olay grubundan sonra, çizimden önce** çalışır, asla bir işleyicinin ortasında değil. Değer
atayabilir, diski bir iş parçacığı aracılığıyla okuyabilir ya da başka herhangi bir şey yapabilir.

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

Ağaçtan kaldırılıp geri konabilen her widget için **efektler `mounted()` içine aittir**:
[`remove()`](../../reference/navkit/widget.md#widgetremove) bütün alt ağacın efektlerini ortadan kaldırır ve geri
konan bir widget yeniden ağaca takılır. `effect()`, `dispose()` metodu efekti daha erken durduran bir tutamaç
döndürür.

Bir efektin içinde bir değeri ona bağımlı olmadan okumak için
[`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) kullanın; genellikle efektin atamak üzere olduğu
özniteliği.

## Uygulama olmadan test etmek

Çalışan bir döngü yokken kuyruktaki efektleri hiçbir şey işlemez. Bir modeli doğrudan değiştiren bir test,
doğrulamadan önce [`settle()`](../../reference/navigator/testing.md#settle) çağırır.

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
