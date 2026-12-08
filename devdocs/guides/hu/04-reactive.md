<!-- source: 6222934c4d1d -->
# Reaktív értékek

A reaktív attribútum sima attribútumnak látszik, de megjegyzi, ki olvasta. Ha megváltoztatja, minden belőle
származtatott érték elavul; az őt kirajzoló widgetek újrarajzolódnak. Mindez a
[`navkit.reactive`](../../reference/navkit/reactive.md) modulban található.

| Deklaráció | Mi ez |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | forrás: egy érték, amelyet Ön ad meg |
| [`computed`](../../reference/navkit/reactive.md#computed) | másokból származtatott érték, amely újraszámolódik, ha azok változása után olvassák |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | *egyetlen példány* reaktív attribútuma, amely egy kifejezést követ |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | mellékhatás, amely a bemenetei változása után újra lefut |

## `reactive` és `computed`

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

Bármely `__dict__`-tel rendelkező objektum hordozhatja őket; egy [`Widget`](../../reference/navkit/widget.md#widget)
esetén bármely reaktív attribútum változása újrarajzolást kér. Módosítható alapértéket a `factory=` paraméterrel
adjon meg: `entries: list = reactive(factory=list)`.

**Az írást a típusannotáció alapján ellenőrzi.** A `count: int = reactive(0)` egy `str` értéket
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) kivétellel (ez egy `TypeError`) utasít
el. Az ellenőrzés kihagyásához annotáljon `Any` típussal, vagy egyáltalán ne annotáljon.

## A gyűjteményeket le kell cserélni

A változást akkor veszi észre, ha az attribútum egy *másik* értéket kap. Egy lista helyben módosítása és
visszaadása semmit sem változtat.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## A számított érték nem írhat

A számított érték tiszta: bármikor újra lefuthat, akár egy rajzolás közepén is. Ha egy ilyenből reaktív
attribútumnak ad értéket, az [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) kivételt dob. Erre
effektet használjon.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Kötések

Az `obj.attr = bind(lambda obj: ...)` egyetlen példány attribútumát egy kifejezéshez köti. A kifejezés az
attribútumot birtokló objektumot kapja; lustán fut, és csak akkor fut újra, ha valami, amit olvasott, megváltozott.
A jelölőnyelv tulajdonságkifejezései erre fordulnak le.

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

- **Ha élő kötés fölé ad értéket, az kivételt dob.** Előbb hívja meg az `unbind()` függvényt, vagy a cseréhez adjon
  meg egy másik `bind()`-ot.
- Az [`unbind()`](../../reference/navkit/reactive.md#unbind), az [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  és a [`peek()`](../../reference/navkit/reactive.md#peek) az attribútumot az osztályattribútumával nevezi meg
  (`Widget.width`), nem karakterlánccal.
- A nem reaktív attribútumra adott `bind()` egyszerűen eltárolódik: semmi sem követi. Az ábrázolása (repr),
  `<unassigned binding ...>`, ezt el is árulja.
- Egy widget olyan tulajdonsága, amelyben maga a widget navigál, például egy panel `path` értéke, nem köthető:
  ahogy a felhasználó mozog, úgy kap értéket. Adjon neki inkább kezdőértéket.

## Effektek

Az effekt azonnal lefut egyszer (így tudja meg, mit olvas), majd újra, ha ezen értékek bármelyike megváltozik.
**Az események kötege után, a rajzolás előtt** fut, soha nem egy kezelő közepén. Értéket adhat, szálon keresztül
olvashat a lemezről, vagy bármi mást tehet.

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

**Az effektek helye a `mounted()`** minden olyan widgetben, amely eltávolítható és visszatehető: a
[`remove()`](../../reference/navkit/widget.md#widgetremove) a teljes részfa effektjeit megszünteti, a visszatett
widget pedig újra csatlakoztatásra kerül. Az `effect()` egy leírót ad vissza, amelynek `dispose()` metódusa
korábban leállítja.

A [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) segítségével úgy olvashat egy értéket egy
effekten belül, hogy nem függ tőle; jellemzően azt az attribútumot, amelynek az effekt éppen értéket készül adni.

## Tesztelés alkalmazás nélkül

Ha nem fut hurok, semmi sem futtatja le a sorba állított effekteket. Az a teszt, amely közvetlenül egy modellt
változtat meg, az ellenőrzés előtt meghívja a [`settle()`](../../reference/navigator/testing.md#settle) függvényt.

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
