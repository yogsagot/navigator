<!-- source: 6222934c4d1d -->
# Reaktivní hodnoty

Reaktivní atribut vypadá jako obyčejný atribut, ale pamatuje si, kdo ho četl. Změňte ho a všechno, co je z něj
odvozené, přestane platit; widgety, které ho vykreslily, se překreslí. Vše najdete v
[`navkit.reactive`](../../reference/navkit/reactive.md).

| Deklarace | Co to je |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | zdroj: hodnota, kterou přiřazujete |
| [`computed`](../../reference/navkit/reactive.md#computed) | hodnota odvozená od jiných, přepočítaná při čtení poté, co se ony změní |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | reaktivní atribut *jedné instance*, který sleduje výraz |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | vedlejší efekt, spuštěný znovu poté, co se změní jeho vstupy |

## `reactive` a `computed`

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

Může je nést jakýkoli objekt s `__dict__`; na [`Widget`](../../reference/navkit/widget.md#widget) si změna
kteréhokoli reaktivního atributu řekne o překreslení. Měnitelnou výchozí hodnotu zadejte pomocí `factory=`:
`entries: list = reactive(factory=list)`.

**Zápis se kontroluje podle anotace.** `count: int = reactive(0)` odmítne `str` výjimkou
[`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (je to `TypeError`). Chcete-li kontrolu
vynechat, anotujte jako `Any`, nebo vůbec.

## Kolekce se musí nahradit

Změna se pozná, když se atributu přiřadí *jiná* hodnota. Upravit seznam na místě a přiřadit ho zpět nezmění nic.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Vypočítaná hodnota nesmí zapisovat

Vypočítaná hodnota je čistá: může být spuštěna znovu kdykoli, i uprostřed vykreslování. Přiřazení do reaktivního
atributu z ní vyvolá [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror). Na to použijte efekt.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Vazby

`obj.attr = bind(lambda obj: ...)` zařídí, že atribut jedné instance sleduje výraz. Výraz dostane objekt, kterému
atribut patří; vyhodnocuje se líně a znovu jen tehdy, když se změnilo něco, co četl. Právě na to se překládají
výrazy vlastností ve značkování.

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

- **Přiřazení hodnoty přes živou vazbu vyvolá výjimku.** Nejprve zavolejte `unbind()`, nebo vazbu nahraďte
  přiřazením jiného `bind()`.
- [`unbind()`](../../reference/navkit/reactive.md#unbind), [`is_bound()`](../../reference/navkit/reactive.md#is_bound)
  a [`peek()`](../../reference/navkit/reactive.md#peek) určují atribut jeho atributem třídy (`Widget.width`), ne
  řetězcem.
- `bind()` na atributu, který není reaktivní, se prostě uloží: nic nesleduje. Prozradí to jeho repr,
  `<unassigned binding ...>`.
- Vlastnost widgetu, po které widget sám naviguje, například `path` panelu, nelze navázat: přiřazuje se, jak se
  uživatel pohybuje. Dejte jí místo toho počáteční hodnotu.

## Efekty

Efekt se spustí jednou hned (tak se dozví, co čte) a pak znovu po každé změně některé z těch hodnot. Běží **po dávce
událostí, před vykreslením**, nikdy uprostřed obsluhy. Smí přiřazovat, číst disk přes vlákno nebo cokoli jiného.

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

**Efekty patří do `mounted()`** u každého widgetu, který lze odebrat a vrátit zpět:
[`remove()`](../../reference/navkit/widget.md#widgetremove) zruší efekty celého podstromu a vrácený widget se připojí
znovu. `effect()` vrací handle, jehož `dispose()` efekt zastaví dříve.

Pomocí [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) přečtete hodnotu uvnitř efektu, aniž by na
ní efekt závisel, typicky atribut, který se efekt chystá přiřadit.

## Testování bez aplikace

Když neběží žádná smyčka, nic nespustí naplánované efekty. Test, který mění model přímo, volá před ověřením
[`settle()`](../../reference/navigator/testing.md#settle).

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
