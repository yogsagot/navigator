<!-- source: 6222934c4d1d -->
# Reaktiw bahalar

Reaktiw atribut ýönekeý atribut ýaly görünýär, ýöne ony kimiň okandygyny ýatda saklaýar. Ony üýtgediň, ondan
alnan ähli zat könelýär; ony çyzan widjetler täzeden çyzylýar. Munuň hemmesi
[`navkit.reactive`](../../reference/navkit/reactive.md) içinde ýerleşýär.

| Yglan etmek | Näme |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | çeşme: siziň berýän bahaňyz |
| [`computed`](../../reference/navkit/reactive.md#computed) | beýlekilerden alnan baha, olar üýtgänsoň okalanda täzeden hasaplanýar |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | aňlatma eýerýän *bir nusganyň* reaktiw atributy |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | girişleri üýtgänsoň täzeden işledilýän goşmaça täsir |

## `reactive` we `computed`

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

Olary `__dict__`-i bolan islendik obýekt göterip biler; [`Widget`](../../reference/navkit/widget.md#widget)-de
islendik reaktiw atributyň üýtgemegi täzeden çyzmagy soraýar. Üýtgeýän adaty bahany `factory=` bilen beriň:
`entries: list = reactive(factory=list)`.

**Ýazgy annotasiýa bilen barlanýar.** `count: int = reactive(0)` `str`-i
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (`TypeError`) bilen ret edýär. Barlagy
geçmek üçin `Any` diýip annotirläň ýa-da asla annotirlemäň.

## Kolleksiýalary çalyşmaly

Üýtgeşme atributa *başga* baha berlende duýulýar. Sanawy öz ýerinde üýtgedip, ony yzyna bermek hiç zady
üýtgetmeýär.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Hasaplanýan baha ýazyp bilmeýär

Hasaplanýan baha arassadyr: ol islendik pursatda, hatda çyzmagyň ortasynda hem täzeden işledilip bilner. Onuň
içinden reaktiw atributa baha bermek [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) kadadan
çykmasyny döredýär. Munuň üçin effekt ulanyň.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Baglamalar

`obj.attr = bind(lambda obj: ...)` bir nusganyň atributyny aňlatma eýerdýär. Aňlatma atributyň eýesi bolan obýekti
alýar; ol ýalta işleýär we diňe okan zatlarynyň biri üýtgände täzeden işleýär. Belgilemäniň häsiýet aňlatmalary
şuňa kompilirlenýär.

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

- **Janly baglamanyň üstünden baha bermek kadadan çykma döredýär.** Ilki `unbind()` ediň ýa-da ony çalyşmak üçin
  başga `bind()` beriň.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  we [`peek()`](../../reference/navkit/reactive.md#peek) atributy setir bilen däl-de, klas atributy bilen
  (`Widget.width`) atlandyrýar.
- Reaktiw däl atributa `bind()` diňe saklanýar: hiç zat oňa eýermeýär. Onuň repr-i, `<unassigned binding ...>`,
  muny açyp görkezýär.
- Widjetiň özüniň ýöräp geçýän häsiýetini, meselem paneliň `path`-yny, baglap bolmaýar: ulanyjy hereket edende oňa
  baha berilýär. Onuň ýerine oňa başlangyç baha beriň.

## Effektler

Effekt derrew bir gezek işleýär (näme okaýandygyny şeýdip öwrenýär), soňra şol bahalaryň islendigi üýtgänsoň ýene
işleýär. Ol **wakalar toplumyndan soň, çyzmazdan öň** işleýär, hiç haçan işleýjiniň ortasynda däl. Ol baha berip,
diski akym arkaly okap ýa-da başga islendik zat edip biler.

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

Aýrylyp, yzyna goýlup bilinjek islendik widjet üçin **effektler `mounted()` içinde bolmaly**:
[`remove()`](../../reference/navkit/widget.md#widgetremove) tutuş kiçi agajyň effektlerini ýok edýär, yzyna
goýlan widjet bolsa täzeden goşulýar. `effect()` dolandyryjy (handle) gaýtarýar, onuň `dispose()`-y ony has ir togtadýar.

Effektiň içinde bahany oňa garaşly bolmazdan okamak üçin
[`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) ulanyň, adatça effektiň baha bermekçi bolýan
atributyny.

## Programmasyz test etmek

Hiç bir sikl işlemeýän bolsa, nobatdaky effektleri hiç zat işletmeýär. Modeli göni üýtgedýän test barlamazdan öň
[`settle()`](../../reference/navigator/testing.md#settle) çagyrýar.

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
