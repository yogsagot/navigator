<!-- source: 5d5c54aadec6 -->
# Widgety z Pythonu

Všetko, čo robí značkovanie, sa dá urobiť v Pythone: značkovanie len generuje Python. Táto stránka v kóde vytvára,
mení, viaže, hľadá, presúva fokus na widgety a odstraňuje ich, a uzatvára pravidlá, o ktoré sa ľahko popáliť.

## Vytváranie

Každý [`Widget`](../../reference/navkit/widget.md#widget) prijíma svoju geometriu a `parent` ako kľúčové argumenty.
Komponent prijíma aj každú vlastnosť, ktorú deklaruje:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Každý potomok, ktorého zostaví značkovanie komponentu, existuje už po konštruktore: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Pridávanie a umiestnenie

`parent.add(child)` (alebo `parent=` v konštruktore) pripojí widget. Ak sa pridá k widgetu, ktorý už je na obrazovke,
okamžite sa rozmiestni a pripojí.

Obyčajný rodič `Widget` rozmiestňuje svojich potomkov do vlastnej veľkosti, pokiaľ niektorá strana nie je
**naviazaná**. Ak chcete potomka umiestniť sami, naviažte ho:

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

Potomkovia komponentu zo značkovania (`Dialog`, `Window`) si ponechávajú, čo dostanú: komponent svojich potomkov nikdy
nerozmiestňuje.

## Vlastný widget, spustený bez obrazovky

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

- Každá obsluha `on_*` je `async def`; synchrónna je odmietnutá už pri vytváraní triedy.
- Obsluha vráti True, keď udalosť spracovala.
- Reaktívny atribút zapísaný kdekoľvek prekreslí všetko, čo ho čítalo.

## Zmena vlastností

Priraďte reaktívny atribút a všetko, čo ho číta, ho nasleduje. Dve veci sú odmietnuté alebo prehliadnuté:

- **Priradenie cez živú väzbu vyvolá výnimku.** Najprv na nej zavolajte `unbind()`.
- **Kolekciu treba nahradiť, nie meniť**, aby sa považovala za zmenenú: `w.items = [*w.items, "new"]`, nikdy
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

`unbind()` pomenúva atribút jeho deklaráciou (`Widget.width`, `Label.text`), nie reťazcom.

**Ustupujúca** (yielding) väzba je predvolená hodnota, ktorú obyčajné priradenie nahradí, namiesto aby bolo odmietnuté.
Takto sú naviazané preložené popisy zo značkovania, a preto `dialog.ok.text = "~S~ave"` funguje cez `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Vzhľad widgetu sa určuje cez `inline_style` alebo `merge_style()`; jeho `style` je vypočítaná hodnota a nedá sa
priradiť.

## Efekty patria do `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) spustí funkciu hneď a znova vždy, keď sa zmení to, čo čítala.
Odstránenie widgetu zruší jeho efekty, preto widget, ktorý sa dá odstrániť a vrátiť späť (každé dialógové okno, každé
okno), ich deklaruje v [`mounted()`](../../reference/navkit/widget.md#widgetmounted), ktorá sa spúšťa pri každom
pripojení. Všetko mimo reaktívneho grafu (časovač, proces) uvoľnite v
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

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

Mimo bežiacej slučky volajte medzi zmenou a čítaním toho, čo efekt urobil, `settle()` z `navigator.testing`.

## Hľadanie widgetov

Neexistuje žiadny dopytovací jazyk; strom tvoria obyčajné atribúty.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Čo chcete získať | Použite |
|---|---|
| potomka zo značkovania | jeho `id` ako atribút: `dialog.ok`, `field.entry` |
| strom | `widget.children`, `widget.parent` |
| aplikáciu | `widget.application` (None, kým nie je pripojený) |
| to, čo má klávesnicu | `app.focused` |
| dialógové okno alebo ponuku navrchu | `app.modal` |
| okná | `desktop.windows()`, `desktop.active_window` |
| ovládacie prvky dialógového okna | `dialog.controls()` |

`Widget.name` je to, čomu zodpovedá selektor `#name` v šablóne štýlov; nie je to id.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) dá widgetu klávesnicu a odpovie, či sa to podarilo: widget
musí mať `can_focus`, byť viditeľný, nie zakázaný, pripojený a vo vnútri dialógového okna navrchu, ak nejaké je.
`app.focus_next()` a `app.focus_next(reverse=True)` sú Tab a Shift+Tab.

**Fokus presúvajte v tom istom volaní, ktoré mení, čo sa zobrazuje**, nikdy nie z efektu, ktorý sa spustí až po celej
dávke udalostí:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Dialógové okno alebo okno určuje, ktorý ovládací prvok dostane klávesnicu ako prvý, pomocou `first_focus`, v
značkovaní alebo ako kľúčový argument.

## Odstraňovanie

`parent.remove(child)` odpojí potomka aj všetko pod ním, spustí ich `unmounting()`, zruší ich efekty a odoberie fokus,
ak bol vo vnútri. Widget sa dá neskôr znova pridať.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Zatváranie okien a dialógových okien

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Nikdy neodstraňujte dialógové okno ani okno z rodiča ručne: `close()` aj odpovie tomu, kto naň čaká, a aktivuje ďalšie
okno.

## Spúšťanie dialógových okien z obslúh

Obsluha, ktorá čaká (await) na dialógové okno, program zmrazí: drží slučku, ktorá by dialógové okno vykreslila a
doručila mu klávesy. Prácu spustite cez `spawn` a skončite:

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

`spawn` potrebuje bežiacu aplikáciu; na widgete, ktorý k žiadnej nie je pripojený, vyvolá výnimku.
