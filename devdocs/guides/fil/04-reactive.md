<!-- source: 6222934c4d1d -->
# Mga reactive value

Mukhang karaniwang attribute ang isang reactive attribute, ngunit naaalala nito kung sino ang bumasa rito. Baguhin
ito, at luma na ang lahat ng hinango mula rito; nagre-repaint ang mga widget na gumuhit nito. Nasa
[`navkit.reactive`](../../reference/navkit/reactive.md) ang lahat ng ito.

| Deklarasyon | Ano ito |
|---|---|
| [`reactive(default)`](../../reference/navkit/reactive.md#reactive) | isang pinagmulan: value na ina-assign mo |
| [`computed`](../../reference/navkit/reactive.md#computed) | value na hinango mula sa iba, nire-recompute kapag binasa pagkatapos magbago ng mga iyon |
| [`bind(expression)`](../../reference/navkit/reactive.md#bind) | reactive attribute ng *isang instance* na sumusunod sa isang expression |
| [`effect(obj, function)`](../../reference/navkit/reactive.md#effect) | side effect na muling pinapatakbo pagkatapos magbago ng mga input nito |

## `reactive` at `computed`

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

Maaaring magdala ng mga ito ang anumang object na may `__dict__`; sa isang
[`Widget`](../../reference/navkit/widget.md#widget), humihingi ng repaint ang pagbabago sa anumang reactive
attribute. Magbigay ng mutable na default gamit ang `factory=`: `entries: list = reactive(factory=list)`.

**Sinusuri ang isang write laban sa annotation.** Tinatanggihan ng `count: int = reactive(0)` ang isang `str` sa
pamamagitan ng [`ReactiveTypeError`](../../reference/navkit/reactive.md#reactivetypeerror) (isang `TypeError`).
I-annotate bilang `Any`, o huwag nang i-annotate, upang laktawan ang pagsusuri.

## Dapat palitan ang mga collection

Napapansin ang pagbabago kapag na-assign sa attribute ang isang *ibang* value. Walang binabago ang pag-mutate ng
isang list sa lugar at ang pag-assign nito pabalik.

```python
panel.entries.append(entry)               # nobody is told
panel.entries = panel.entries             # still nobody: the same object

panel.entries = [*panel.entries, entry]   # a new list: noticed
widget.classes = widget.classes | {"hot"} # frozensets the same way (or add_class())
```

## Hindi maaaring mag-write ang isang computed

Pure ang isang computed: maaari itong muling patakbuhin anumang sandali, kahit sa gitna ng isang paint. Nagre-raise
ng [`ReactiveError`](../../reference/navkit/reactive.md#reactiveerror) ang pag-assign ng reactive attribute mula sa
isang computed. Gumamit ng effect para doon.

```python
class Panel(Widget):
    @computed
    def total(self):
        self.status = "counting"  # ReactiveError: Panel.total is computed and may not assign Panel.status
        return sum(entry.size for entry in self.entries)
```

## Mga binding

Pinasusunod ng `obj.attr = bind(lambda obj: ...)` ang attribute ng isang instance sa isang expression. Natatanggap ng
expression ang object na may-ari ng attribute; tumatakbo ito nang lazy at muling tumatakbo lang kapag may nagbago sa
binasa nito. Ito ang kinokompile mula sa mga property expression ng markup.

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

- **Nagre-raise ang pag-assign ng value sa ibabaw ng isang buhay na binding.** Mag-`unbind()` muna, o mag-assign ng
  ibang `bind()` upang palitan ito.
- Pinapangalanan ng [`unbind()`](../../reference/navkit/reactive.md#unbind),
  [`is_bound()`](../../reference/navkit/reactive.md#is_bound) at [`peek()`](../../reference/navkit/reactive.md#peek)
  ang attribute sa pamamagitan ng class attribute nito (`Widget.width`), hindi ng isang string.
- Ang `bind()` sa isang attribute na hindi reactive ay iniimbak lang: walang sumusunod. Ibinubunyag iyon ng repr
  nito, `<unassigned binding ...>`.
- Ang property ng widget na ang widget mismo ang naglilibot, gaya ng `path` ng isang panel, ay hindi maaaring
  i-bind: ina-assign ito habang gumagalaw ang user. Bigyan ito ng panimulang value sa halip.

## Mga effect

Tumatakbo agad nang isang beses ang isang effect (sa ganoon nito nalalaman kung ano ang binabasa nito), pagkatapos ay
muli kapag nagbago ang alinman sa mga value na iyon. Tumatakbo ito **pagkatapos ng batch ng mga event, bago ang
paint**, hindi kailanman sa gitna ng isang handler. Maaari itong mag-assign, magbasa ng disk sa pamamagitan ng isang
thread, o gumawa ng anupaman.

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

**Nasa `mounted()` ang mga effect** para sa anumang widget na maaaring alisin at ibalik:
dini-dispose ng [`remove()`](../../reference/navkit/widget.md#widgetremove) ang mga effect ng buong subtree, at
muling nima-mount ang widget na ibinalik. Nagbabalik ang `effect()` ng handle na ang `dispose()` ay humihinto rito
nang mas maaga.

Gamitin ang [`peek(obj, Class.attr)`](../../reference/navkit/reactive.md#peek) upang bumasa ng value sa loob ng isang
effect nang hindi umaasa rito, karaniwan ang attribute na malapit nang i-assign ng effect.

## Pagte-test nang walang application

Kapag walang loop na tumatakbo, walang nagpapatakbo sa mga effect na nakapila. Tinatawag ng test na direktang
nagbabago ng isang model ang [`settle()`](../../reference/navigator/testing.md#settle) bago mag-assert.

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
