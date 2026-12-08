<!-- source: 5d5c54aadec6 -->
# Widgety z Pythonu

Vše, co dělá značkování, lze udělat v Pythonu: značkování jen generuje Python. Tato stránka v kódu sestavuje, mění,
navazuje, hledá, zaměřuje a odstraňuje widgety a na závěr uvádí pravidla, na která se snadno doplácí.

## Vytváření

Každý [`Widget`](../../reference/navkit/widget.md#widget) přijímá svou geometrii a `parent` jako klíčové argumenty.
Komponenta navíc přijímá každou vlastnost, kterou deklaruje:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Každý potomek, kterého sestaví značkování komponenty, existuje už po konstruktoru: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Přidávání a umístění

`parent.add(child)` (nebo `parent=` v konstruktoru) připojí widget. Pokud se přidá k widgetu, který už je na
obrazovce, je ihned rozvržen a připojen.

Obyčejný rodič `Widget` rozvrhne své potomky do své vlastní velikosti, pokud některá strana není **navázaná**. Chcete-li
potomka umístit sami, navažte ho:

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

Potomci komponenty ze značkování (`Dialog`, `Window`) si ponechají to, co dostanou: komponenta své potomky nikdy
nerozvrhuje.

## Vlastní widget, spuštěný bez obrazovky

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

- Každá obsluha `on_*` je `async def`; synchronní je odmítnuta už při vytvoření třídy.
- Obsluha vrací True, pokud událost spotřebovala.
- Reaktivní atribut zapsaný kdekoli překreslí vše, co ho četlo.

## Změna vlastností

Přiřaďte reaktivní atribut a vše, co ho čte, se přizpůsobí. Dvě věci jsou odmítnuty nebo přehlédnuty:

- **Přiřazení přes živou vazbu vyvolá výjimku.** Nejdřív ji zrušte pomocí `unbind()`.
- **Kolekci je nutné nahradit, ne měnit**, aby se počítala jako změněná: `w.items = [*w.items, "new"]`, nikdy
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

`unbind()` označuje atribut jeho deklarací (`Widget.width`, `Label.text`), ne řetězcem.

**Ustupující** (yielding) vazba je výchozí hodnota, kterou obyčejné přiřazení nahradí, místo aby bylo odmítnuto.
Přeložené popisky značkování jsou navázány právě tak, a proto `dialog.ok.text = "~S~ave"` funguje přes `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Vzhled widgetu se zadává pomocí `inline_style` nebo `merge_style()`; jeho `style` je vypočítaný a nelze ho přiřadit.

## Efekty patří do `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) spustí funkci hned a pak znovu pokaždé, když se změní to, co
četla. Odstranění widgetu zruší jeho efekty, takže widget, který lze odstranit a vrátit zpět (každé dialogové okno,
každé okno), je deklaruje v [`mounted()`](../../reference/navkit/widget.md#widgetmounted), která se spouští při každém
připojení. Vše mimo reaktivní graf (časovač, proces) uvolněte v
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

Mimo běžící smyčku volejte mezi změnou a čtením toho, co efekt udělal, `settle()` z `navigator.testing`.

## Hledání widgetů

Žádný dotazovací jazyk není; strom tvoří obyčejné atributy.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Co hledáte | Použijte |
|---|---|
| potomka ze značkování | jeho `id` jako atribut: `dialog.ok`, `field.entry` |
| strom | `widget.children`, `widget.parent` |
| aplikaci | `widget.application` (None, dokud není připojen) |
| co má klávesnici | `app.focused` |
| dialogové okno nebo nabídku navrchu | `app.modal` |
| okna | `desktop.windows()`, `desktop.active_window` |
| ovládací prvky dialogového okna | `dialog.controls()` |

`Widget.name` je to, s čím se shoduje selektor `#name` v šabloně stylů; není to id.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) dá widgetu klávesnici a odpoví, zda to šlo: widget musí mít
`can_focus`, být viditelný, nesmí být zakázaný, musí být připojený a uvnitř dialogového okna navrchu, pokud nějaké je.
`app.focus_next()` a `app.focus_next(reverse=True)` jsou Tab a Shift+Tab.

**Fokus přesouvejte ve stejném volání, které mění, co je zobrazeno**, nikdy z efektu, který se spustí až po celé
dávce událostí:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Dialogové okno nebo okno určuje, který ovládací prvek dostane klávesnici jako první, pomocí `first_focus`, ve
značkování nebo jako klíčový argument.

## Odstraňování

`parent.remove(child)` odpojí potomka a vše pod ním, spustí jejich `unmounting()`, zruší jejich efekty a odebere
fokus, pokud byl uvnitř. Widget lze později znovu přidat.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Zavírání oken a dialogových oken

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Nikdy neodstraňujte dialogové okno ani okno z jeho rodiče ručně: `close()` také odpoví tomu, kdo na ně čeká, a
aktivuje další okno.

## Spouštění dialogových oken z obsluh

Obsluha, která čeká na dialogové okno, program zmrazí: drží smyčku, která by dialog vykreslila a doručila mu klávesy.
Spusťte práci pomocí `spawn` a vraťte se:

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

`spawn` potřebuje běžící aplikaci; na widgetu, který k žádné není připojen, vyvolá výjimku.
