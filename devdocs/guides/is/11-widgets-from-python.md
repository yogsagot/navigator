<!-- source: 5d5c54aadec6 -->
# Viðmótshlutar úr Python

Allt sem ívaf gerir er hægt að gera í Python: ívaf myndar aðeins Python-kóða. Á þessari síðu eru viðmótshlutar
smíðaðir, þeim breytt, þeir bundnir, fundnir, fá fókus og eru fjarlægðir í kóða, og að lokum farið yfir reglurnar
sem bíta.

## Smíði

Hver [`Widget`](../../reference/navkit/widget.md#widget) tekur staðsetningu sína, stærð og `parent` sem lykilorðsrök.
Íhlutur tekur auk þess hvern þann eiginleika sem hann lýsir yfir:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Hvert barn sem ívaf íhlutar smíðar er þegar til staðar eftir smiðinn: `dialog.ok`, `dialog.cancel`, `host.entry`.

## Að bæta við og staðsetja

`parent.add(child)` (eða `parent=` í smiðnum) tengir viðmótshluta. Sé honum bætt við viðmótshluta sem er þegar á
skjánum er honum raðað upp og hann settur upp (mounted) samstundis.

Venjulegt `Widget`-foreldri raðar börnum sínum upp í eigin stærð nema hlið sé **bundin**. Til að staðsetja barn
sjálfur skaltu binda það:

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

Börn ívafsíhlutar (`Dialog`, `Window`) halda því sem þeim er gefið: íhlutur raðar aldrei börnum sínum upp.

## Eigin viðmótshluti, keyrður skjálaust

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

- Hver `on_*`-meðhöndlari er `async def`; samstilltum er hafnað þegar klasinn er búinn til.
- Meðhöndlari skilar True þegar hann hefur afgreitt atburðinn.
- Hvarfgjörn eigind sem er skrifað í hvar sem er endurteiknar allt sem las hana.

## Að breyta eiginleikum

Úthlutaðu hvarfgjarnri eigind og allt sem les hana fylgir á eftir. Tvennu er hafnað eða það fer framhjá:

- **Úthlutun yfir lifandi bindingu kastar villu.** Losaðu hana fyrst með `unbind()`.
- **Safni verður að skipta út, ekki breyta**, til að það teljist breytt: `w.items = [*w.items, "new"]`, aldrei
  `w.items.append("new")`.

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

`unbind()` nefnir eigindina eftir yfirlýsingu hennar (`Widget.width`, `Label.text`), ekki með streng.

**Víkjandi** (yielding) binding er sjálfgefið gildi sem venjuleg úthlutun leysir af hólmi í stað þess að vera hafnað.
Þýddir textar ívafs eru bundnir þannig, og þess vegna virkar `dialog.ok.text = "~S~ave"` yfir `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Útliti viðmótshluta er lýst með `inline_style` eða `merge_style()`; `style` hans er reiknað gildi og því er ekki
hægt að úthluta.

## Áhrifaföll eiga heima í `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) keyrir fall strax og aftur í hvert sinn sem það sem það las
breytist. Þegar viðmótshluti er fjarlægður er áhrifaföllum hans fargað, svo viðmótshluti sem má fjarlægja og setja
aftur (hver svargluggi, hver gluggi) lýsir þeim yfir í
[`mounted()`](../../reference/navkit/widget.md#widgetmounted), sem keyrir við hverja tengingu. Losaðu allt utan
hvarfgjarna netsins (tímastilli, ferli) í [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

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

Utan keyrandi lykkju skaltu kalla á `settle()` úr `navigator.testing` milli breytingar og þess að lesa hvað
áhrifafall gerði.

## Að finna viðmótshluta

Það er ekkert fyrirspurnarmál; tréð er venjulegar eigindir.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Til að ná í | Notaðu |
|---|---|
| barn úr ívafi | `id` þess sem eigind: `dialog.ok`, `field.entry` |
| tréð | `widget.children`, `widget.parent` |
| forritið | `widget.application` (None þar til tengt) |
| það sem hefur lyklaborðið | `app.focused` |
| svargluggann eða valmyndina efst | `app.modal` |
| gluggana | `desktop.windows()`, `desktop.active_window` |
| stýringar svarglugga | `dialog.controls()` |

`Widget.name` er það sem veljarinn `#name` í stílblaði passar við; það er ekki auðkenni (id).

## Fókus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) gefur viðmótshluta lyklaborðið og svarar hvort það tókst:
hann verður að hafa `can_focus`, vera sýnilegur, ekki óvirkur, tengdur, og inni í efsta svarglugganum ef einhver er.
`app.focus_next()` og `app.focus_next(reverse=True)` eru Tab og Shift+Tab.

**Færðu fókusinn í sama kalli og breytir því sem er sýnt**, aldrei úr áhrifafalli, sem keyrir aðeins á eftir allri
runu atburða:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Svargluggi eða gluggi segir hvaða stýring fær lyklaborðið fyrst með `first_focus`, í ívafi eða sem lykilorðsrök.

## Að fjarlægja

`parent.remove(child)` tekur barnið niður og allt undir því, keyrir `unmounting()` þeirra, fargar áhrifaföllum þeirra
og sleppir fókusnum ef hann var þar inni. Viðmótshlutanum má bæta við aftur síðar.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Að loka gluggum og svargluggum

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Fjarlægðu aldrei svarglugga eða glugga úr foreldri hans í höndunum: `close()` svarar líka þeim sem bíður eftir honum
og virkjar næsta glugga.

## Að ræsa svarglugga úr meðhöndlurum

Meðhöndlari sem bíður eftir svarglugga frystir forritið: hann heldur lykkjunni sem ætti að teikna svargluggann og
koma lyklum til hans. Ræstu verkið með `spawn` og snúðu til baka:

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

`spawn` þarf forrit í gangi; það kastar villu á viðmótshluta sem er ekki tengdur neinu.
