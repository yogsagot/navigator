<!-- source: 5d5c54aadec6 -->
# Lūgreiki nu Python

Vysu, kū dora īzeimēšona, var izdareit Python: īzeimēšona viņ ģenerej Python. Itymā lopā lūgreiki (widgets) kodā teik izveiduoti, maineiti, pīsaisteiti, atrosti, dabon fokusu i teik nūjimti, i teik aptvarti nūteikumi, kas kūž.

## Izveiduošona

Kotrs [`Widget`](../../reference/navkit/widget.md#widget) pījam sovu geometreju i `parent` kai atslāgys vuordus. Komponents pījam ari kotru eipašeibu, kū jys deklarej:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Kotrs bārns, kū izveido komponenta īzeimēšona, jau ir tur piec konstruktora: `dialog.ok`, `dialog.cancel`, `host.entry`.

## Pīvīnuošona i izvītuošona

`parent.add(child)` (voi `parent=` konstruktorā) pīvīnoj lūgreiku. Ka tys pīvīnuots lūgreikam, kas jau ir iz ekrana, tys tyuleņ teik izkuortuots i pīmontēts.

Parosts `Widget` vacuoks izkuortoj sovus bārnus sovā lelumā, ka vīn kaida mola nav **pīsaisteita**. Kab nūvītuotu bārnu pats, pīsaistit jū:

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

Īzeimēšonys komponenta (`Dialog`, `Window`) bārni pataur tū, kū jim dūd: komponents nikod naizkuortoj sovus bārnus.

## Sovs lūgreiks, paleists bez ekrana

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

- Kotrs `on_*` apstruoduotuojs ir `async def`; sinhrons teik nūraideits, kod klase teik taiseita.
- Apstruoduotuojs atgrīž True, kod jys nūtykumu ir patērējs.
- Reaktivs atributs, kas kur nakur īraksteits, puorzeimej vysu, kas jū ir nūlasejs.

## Eipašeibu maiņa

Pīškirit reaktivam atributam vierteibu, i vyss, kas jū nūlosa, sekoj. Divys lītys teik nūraideitys voi palaistys garum:

- **Pīškieršona puori dzeivai pīsaistei izraisa izjāmumu.** Vyspyrms `unbind()`.
- **Kolekceju vajag aizstuot, a na maineit**, kab tei skaiteitūs maineita: `w.items = [*w.items, "new"]`, nikod `w.items.append("new")`.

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

`unbind()` nūsauc atributu piec juo deklaracejis (`Widget.width`, `Label.text`), a na ar virkni.

**Pīkuopeiga** (yielding) pīsaiste ir nūklusiejums, kū parosta pīškieršona aizstuoj, a na nūraida. Īzeimēšonys tulkuotī paraksti ir pīsaisteiti tai, tuodēļ `dialog.ok.text = "~S~ave"` dorbojās puori `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Lūgreika izskots teik veiduots ar `inline_style` voi `merge_style()`; juo `style` ir aprēķinuots i jam navar pīškiert vierteibu.

## Efekti pīder `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) izpylda funkceju tagad i vēļreiz, kod mainuos tys, kū jei nūlaseja. Lūgreika nūjimšona likvidej juo efektus, tuodēļ lūgreiks, kū var nūjimt i līkt atpakaļ (kotrs dialogs, kotrs lūgs), tūs deklarej [`mounted()`](../../reference/navkit/widget.md#widgetmounted), kas teik izpyldeits ik reizi, kod lūgreiks teik pīvīnuots. Atlaidit vysu, kas ir uorpus reaktivuo grafa (taimeri, procesu), [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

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

Uorpus struoduojūša cikla izsaucit `settle()` nu `navigator.testing` storp maiņu i tuo nūlaseišonu, kū efekts izdareja.

## Lūgreiku atrasšona

Vaicuojumu volūdys nav; kūks ir parostai atributi.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Kab sasnāgtu | Lītuojit |
|---|---|
| īzeimēšonys bārnu | juo `id` kai atributu: `dialog.ok`, `field.entry` |
| kūku | `widget.children`, `widget.parent` |
| lītuotni | `widget.application` (None, cikom nav pīvīnuots) |
| tū, kam ir tastatura | `app.focused` |
| dialogu voi izvieļni viersā | `app.modal` |
| lūgus | `desktop.windows()`, `desktop.active_window` |
| dialoga vadeiklys | `dialog.controls()` |

`Widget.name` ir tys, kam atbylst selektors `#name` stilu lopā; tys nav id.

## Fokuss

[`focus()`](../../reference/navkit/widget.md#widgetfocus) dūd lūgreikam tastaturu i atbiļd, voi tys izadeve: lūgreikam vajag `can_focus`, jam juobyun radzamam, na atslāgtam, pīvīnuotam i īkšā viersejā dialogā, ka taids ir. `app.focus_next()` i `app.focus_next(reverse=True)` ir Tab i Shift+Tab.

**Puorvītojit fokusu tymā pošā izsaukumā, kas maina tū, kas ir ruodeits**, nikod nu efekta, kas teik izpyldeits viņ piec vysys nūtykumu paketis:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Dialogs voi lūgs pasoka, kura vadeikla dabon tastaturu pyrmuo, ar `first_focus`, īzeimēšonā voi kai atslāgys vuordu.

## Nūjimšona

`parent.remove(child)` atmontej bārnu i vysu zam juo, izpylda jūs `unmounting()`, likvidej jūs efektus i nūjam fokusu, ka tys beja īkšā. Lūgreiku vāluok var pīvīnuot vēļreiz.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Lūgu i dialogu aiztaiseišona

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Nikod nanūjamit dialogu voi lūgu nu juo vacuoka ar rūku: `close()` ari atbiļd tam, kas jū gaida, i aktivej nuokamū lūgu.

## Dialogu paleišona nu apstruoduotuoju

Apstruoduotuojs, kas gaida dialogu, sastiņdzynoj programu: tys aizjam ciklu, kuram vajadzātu zeimēt dialogu i nūdūt jam taustenus. Paleidit dorbu ar `spawn` i atsagrīzit:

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

`spawn` vajag struoduojūšys lītuotnis; tys izraisa izjāmumu lūgreikam, kas nav pī taidys pīvīnuots.
