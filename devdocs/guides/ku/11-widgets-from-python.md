<!-- source: 5d5c54aadec6 -->
# Widget ji Python

Her tiştê ku nîşankirin (markup) dike bi Python-ê jî dikare were kirin: nîşankirin tenê Python-ê çêdike. Ev rûpel
widgetan di kodê de ava dike, diguherîne, girê dide, dibîne, fokusê didiyê û radike, û bi
qaydeyên ku pirsgirêkan derdixin bi dawî dibe.

## Avakirin

Her [`Widget`](../../reference/navkit/widget.md#widget) geometriya xwe û `parent` wekî keyword digire. Pêkhateyek
(component) her taybetmendiyeke (property) ku diyar dike jî digire:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Her zarokê ku nîşankirina pêkhateyekê ava dike, piştî constructor-ê jixwe heye: `dialog.ok`, `dialog.cancel`,
`host.entry`.

## Zêdekirin û bicihkirin

`parent.add(child)` (an `parent=` di constructor-ê de) widgetekê girê dide. Heke li widgeteke ku jixwe li ser ekranê
ye were zêdekirin, yekser tê rêzkirin û mount kirin.

Widgeteke `Widget` a sade ya dêûbav zarokên xwe di nav mezinahiya xwe de rêz dike, heta ku aliyek **girêdayî** nebe.
Ji bo ku tu zarokekî bi xwe bi cih bikî, wî girê bide:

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

Zarokên pêkhateyeke nîşankirinê (`Dialog`, `Window`) tiştê ku ji wan re tê dayîn diparêzin: pêkhate qet zarokên xwe
rêz nake.

## Widgeteke te bi xwe, bê dîmender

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

- Her handlerê (destgirê bûyeran) `on_*` `async def` e; yekî hevdem dema ku class tê çêkirin tê redkirin.
- Handler dema ku bûyer xwar True vedigerîne.
- Atrîbuteke reaktîf li ku derê were nivîsandin, her tiştê ku ew xwendiye dîsa xêz dike.

## Guhertina taybetmendiyan

Nirxekê bide atrîbuteke reaktîf û her tiştê ku wê dixwîne li pey diçe. Du tişt tên redkirin an ji bîr dibin:

- **Nirxdayîna li ser girêdaneke zindî îstîsnayekê davêje.** Pêşî bi `unbind()` girêdanê rake.
- **Komek (collection) divê bi yeke nû were guhertin, ne di cih de**, da ku wekî guherî were hesibandin: `w.items = [*w.items, "new"]`, qet `w.items.append("new")` na.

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

`unbind()` navê atrîbutê bi diyarkirina wê dide (`Widget.width`, `Label.text`), ne bi rêzikekê.

Girêdaneke **yielding** (ku rê dide) nirxeke pêşdanasîn e ku nirxdayîneke sade li şûna redkirinê wê diguherîne.
Sernavên wergerandî yên nîşankirinê bi vî awayî tên girêdan, ji ber vê `dialog.ok.text = "~S~ave"` li ser
`text: "O~K~"` dixebite:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Xuyabûna widgetekê bi `inline_style` an `merge_style()` tê nivîsandin; `style`-a wê hesabkirî ye û nirx nayê
dayîn.

## Bandor dikevin `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) (bandor) fonksiyonekê niha dixebitîne û dîsa her car ku tiştê ku
xwendiye diguhere. Rakirina widgetekê bandorên wê ji holê radike, ji ber vê widgeteke ku dikare were rakirin û dîsa
were danîn (her diyalog, her pace) wan di [`mounted()`](../../reference/navkit/widget.md#widgetmounted) de diyar
dike, ku di her girêdanê de dixebite. Tiştê derveyî grafa reaktîf (demjimêrek, pêvajoyek) di
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) de berde.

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

Derveyî xelekeke ku dixebite, di navbera guhertinekê û xwendina tiştê ku bandorek kiriye de `settle()` ji
`navigator.testing` bang bike.

## Dîtina widgetan

Zimanekî pirsê tune; dar atrîbutên sade ne.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Ji bo gihîştina | Bikar bîne |
|---|---|
| zarokekî nîşankirinê | `id`-ya wî wekî atrîbut: `dialog.ok`, `field.entry` |
| darê | `widget.children`, `widget.parent` |
| sepanê | `widget.application` (heta girêdanê None) |
| ya ku klavye li ba wê ye | `app.focused` |
| diyalog an menuya li jor | `app.modal` |
| paceyan | `desktop.windows()`, `desktop.active_window` |
| kontrolên diyalogekê | `dialog.controls()` |

`Widget.name` ew e ku hilbijêrekî (selector) `#name` di pelê şêwazan de pê re li hev tê; ew ne id e.

## Fokus

[`focus()`](../../reference/navkit/widget.md#widgetfocus) klavyeyê dide widgetekê û bersiv dide ka kariye an na: divê
`can_focus` hebe, xuya be, ne neçalak be, girêdayî be, û heke diyalogek li jor hebe di nav wê de be.
`app.focus_next()` û `app.focus_next(reverse=True)` `Tab` û `Shift+Tab` in.

**Fokusê di heman bangê de bibe ku tiştê nîşandayî diguherîne**, qet ji bandorekê na, ku tenê piştî tevahiya koma
bûyeran dixebite:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Diyalog an pace bi `first_focus` dibêje ka kîjan kontrol pêşî klavyeyê digire, di nîşankirinê de an wekî keyword.

## Rakirin

`parent.remove(child)` zarok û her tiştê di binê wî de unmount dike, `unmounting()`-a wan dixebitîne, bandorên wan ji
holê radike û heke fokus di hundir de bû wê berdide. Widget dikare paşê dîsa were zêdekirin.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Girtina pace û diyalogan

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Qet diyalogekê an paceyekê bi destan ji dêûbavê wê ranake: `close()` bersivê jî dide yê ku li benda wê ye û paceya
din çalak dike.

## Destpêkirina diyalogan ji handleran

Handlerek ku li benda diyalogekê dimîne (`await`) bernameyê dicemidîne: ew xeleka ku dê diyalogê xêz bike û
bişkojkên wê bigihîne digire. Karê bi `spawn` bide destpêkirin û vegere:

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

`spawn` sepaneke ku dixebite dixwaze; li ser widgeteke ku bi yekê ve ne girêdayî be îstîsnayekê davêje.
