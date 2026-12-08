<!-- source: 5d5c54aadec6 -->
# Widgetak Pythonetik

Markaketak egiten duen guztia Pythonen egin daiteke: markaketak Python kodea sortu besterik ez du egiten. Orri honek widgetak kodean eraiki, aldatu, lotu, aurkitu, fokuratu eta kentzen ditu, eta arazoak ematen dituzten arauekin amaitzen da.

## Eraikitzea

[`Widget`](../../reference/navkit/widget.md#widget) orok bere geometria eta `parent` gako-hitzezko argumentu gisa hartzen ditu. Osagai batek, gainera, deklaratzen duen propietate bakoitza hartzen du:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Osagai baten markaketak eraikitzen duen haur oro eraikitzailearen ondoren hor dago jada: `dialog.ok`, `dialog.cancel`, `host.entry`.

## Gehitzea eta kokapena

`parent.add(child)` metodoak (edo eraikitzaileko `parent=` argumentuak) widget bat atxikitzen du. Pantailan dagoeneko dagoen widget bati gehituta, berehala antolatu eta muntatzen da.

`Widget` soil bat gurasoa denean, bere haurrak bere tamainaren barruan antolatzen ditu, alde bat **lotuta** ez badago behintzat. Haur bat zuk zeuk kokatzeko, lotu ezazu:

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

Markaketa-osagai baten haurrek (`Dialog` bat, `Window` bat) ematen zaiena gordetzen dute: osagai batek ez ditu inoiz bere haurrak antolatzen.

## Zure widget propio bat, pantailarik gabe exekutatua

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

- `on_*` kudeatzaile oro `async def` da; sinkrono bat baztertu egiten da klasea sortzen denean.
- Kudeatzaile batek True itzultzen du gertaera kontsumitu duenean.
- Atributu erreaktibo bat edonon idatzita, hura irakurri duen guztia berriro margotzen da.

## Propietateak aldatzea

Esleitu atributu erreaktibo bat, eta hura irakurtzen duen guztiak jarraituko dio. Bi gauza baztertu egiten dira edo ez dira antzematen:

- **Lotura bizi baten gainean esleitzeak salbuespena jaurtitzen du.** Askatu lehenik `unbind()` bidez.
- **Bilduma bat ordeztu egin behar da, ez aldatu**, aldatutzat har dadin: `w.items = [*w.items, "new"]`, inoiz ez `w.items.append("new")`.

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

`unbind()` funtzioak atributua bere deklarazioaren bidez izendatzen du (`Widget.width`, `Label.text`), ez kate baten bidez.

Lotura **amore ematen duena** (yielding) balio lehenetsi bat da, esleipen soil batek baztertu beharrean ordezten duena. Markaketaren epigrafe itzuliak horrela lotzen dira, eta horregatik dabil `dialog.ok.text = "~S~ave"` `text: "O~K~"` lerroaren gainean:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Widget baten itxura `inline_style` edo `merge_style()` bidez idazten da; bere `style` kalkulatua da, eta ezin zaio esleitu.

## Efektuak `mounted()` metodoan doaz

[`effect`](../../reference/navkit/reactive.md#effect) batek funtzio bat exekutatzen du orain, eta berriro irakurri duena aldatzen den bakoitzean. Widget bat kentzeak bere efektuak deuseztatzen ditu; beraz, kendu eta berriro jar daitekeen widget batek (elkarrizketa-koadro guztiek, leiho guztiek) [`mounted()`](../../reference/navkit/widget.md#widgetmounted) metodoan deklaratzen ditu, atxikitze bakoitzean exekutatzen baita. Askatu grafo erreaktibotik kanpoko edozer (tenporizadore bat, prozesu bat) [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) metodoan.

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

Begizta bat exekutatzen ari ez denean, deitu `navigator.testing` moduluko `settle()` funtzioari aldaketa baten eta efektu batek egindakoa irakurtzearen artean.

## Widgetak aurkitzea

Ez dago kontsulta-lengoaiarik; zuhaitza atributu soilez osatuta dago.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Zertara iristeko | Erabili |
|---|---|
| markaketa-haur bat | bere `id` atributu gisa: `dialog.ok`, `field.entry` |
| zuhaitza | `widget.children`, `widget.parent` |
| aplikazioa | `widget.application` (None atxiki arte) |
| teklatua duena | `app.focused` |
| goiko elkarrizketa-koadroa edo menua | `app.modal` |
| leihoak | `desktop.windows()`, `desktop.active_window` |
| elkarrizketa-koadro baten kontrolak | `dialog.controls()` |

`Widget.name` da estilo-orri bateko `#name` hautatzaile batek bat egiten duena; ez da id bat.

## Fokua

[`focus()`](../../reference/navkit/widget.md#widgetfocus) metodoak teklatua ematen dio widget bati eta erantzuten du eman ahal izan dion ala ez: widgetak `can_focus` izan behar du, ikusgai egon, desgaituta ez egon, atxikita egon, eta goiko elkarrizketa-koadroaren barruan egon, halakorik badago. `app.focus_next()` eta `app.focus_next(reverse=True)` Tab eta Shift+Tab dira.

**Mugitu fokua erakusten dena aldatzen duen dei berean**, inoiz ez efektu batetik, efektua gertaeren sorta osoaren ondoren bakarrik exekutatzen baita:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Elkarrizketa-koadro edo leiho batek `first_focus` bidez adierazten du zein kontrolek jasotzen duen teklatua lehenik, markaketan edo gako-hitzezko argumentu gisa.

## Kentzea

`parent.remove(child)` metodoak haurra eta haren azpiko guztia desmuntatzen ditu, haien `unmounting()` exekutatzen du, haien efektuak deuseztatzen ditu eta fokua kentzen du barruan bazegoen. Widgeta geroago berriro gehi daiteke.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Leihoak eta elkarrizketa-koadroak ixtea

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Ez kendu inoiz elkarrizketa-koadro edo leiho bat bere gurasotik eskuz: `close()` metodoak, gainera, haren zain dagoenari erantzuten dio eta hurrengo leihoa aktibatzen du.

## Elkarrizketa-koadroak kudeatzaileetatik abiaraztea

Elkarrizketa-koadro baten zain (await) geratzen den kudeatzaile batek programa izozten du: elkarrizketa-koadroa margotu eta haren teklak entregatuko lituzkeen begizta hartuta dauka. Abiarazi lana `spawn` bidez eta itzuli:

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

`spawn` metodoak exekutatzen ari den aplikazio bat behar du; salbuespena jaurtitzen du aplikazio bati atxikita ez dagoen widget batean.
