<!-- source: 5d5c54aadec6 -->
# Wijeti kutoka Python

Kila kitu ambacho markup hufanya kinaweza kufanywa kwa Python: markup huzalisha Python tu. Ukurasa huu hujenga, hubadilisha, hufunga, hutafuta, huelekeza lengo na huondoa wijeti kwa msimbo, na humalizia kwa kanuni zinazosababisha makosa mara nyingi.

## Kujenga

Kila [`Widget`](../../reference/navkit/widget.md#widget) hupokea jiometri yake na `parent` kama hoja za maneno muhimu (keywords). Kijenzi pia hupokea kila sifa (property) kinachotangaza:

```python
from navkit.widget import Widget
from navml.widgets import Button, Dialog, Field, Label

root = Widget(width=80, height=24)
panel = Widget(parent=root, x=0, y=1, width=40, height=20)   # added to root
dialog = Dialog(title="Connect", buttons="ok-cancel", modal_width=50, modal_height=9)
host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8)
ok = Button("~G~o", parent=dialog, x=2, y=5, width=11, height=2, default=True)
```

Kila mtoto ambaye markup ya kijenzi hujenga tayari yupo baada ya kiunda (constructor): `dialog.ok`, `dialog.cancel`, `host.entry`.

## Kuongeza na kuweka mahali

`parent.add(child)` (au `parent=` katika kiunda) huambatisha wijeti. Ikiongezwa kwenye wijeti ambayo tayari iko kwenye skrini, hupangwa na kupachikwa (mount) mara moja.

Mzazi wa `Widget` ya kawaida hupanga watoto wake ndani ya ukubwa wake mwenyewe isipokuwa upande mmoja **umefungwa** (bound). Ili kumweka mtoto mahali wewe mwenyewe, mfunge:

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

Watoto wa kijenzi cha markup (`Dialog`, `Window`) hubaki na kile walichopewa: kijenzi hakipangi watoto wake kamwe.

## Wijeti yako mwenyewe, ikiendeshwa bila skrini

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

- Kila kishughulikiaji cha `on_*` ni `async def`; cha kisawazishi (synchronous) hukataliwa darasa linapoundwa.
- Kishughulikiaji hurudisha True kinapokuwa kimelitumia tukio.
- Atribuuti tendaji (reactive) iliyoandikwa mahali popote huchora upya chochote kilichoisoma.

## Kubadilisha sifa

Weka thamani kwenye atribuuti tendaji na kila kinachoisoma hufuata. Mambo mawili hukataliwa au hukosekana:

- **Kuweka thamani juu ya ufungaji ulio hai hutupa hitilafu.** Kwanza ifungue kwa `unbind()`.
- **Mkusanyiko lazima ubadilishwe kwa mpya, si kurekebishwa ndani**, ili uhesabiwe kuwa umebadilika: `w.items = [*w.items, "new"]`, kamwe si `w.items.append("new")`.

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

`unbind()` hutaja atribuuti kwa tangazo lake (`Widget.width`, `Label.text`), si kwa mfuatano wa herufi.

Ufungaji **unaokubali kubadilishwa** (yielding) ni chaguo-msingi ambalo uwekaji wa kawaida hulibadilisha badala ya kukataliwa. Maelezo yaliyotafsiriwa ya markup hufungwa kwa njia hiyo, ndiyo sababu `dialog.ok.text = "~S~ave"` hufanya kazi juu ya `text: "O~K~"`:

```python
from navkit.i18n import tr
from navkit.reactive import bind
from navml.widgets import Label

caption = Label()
caption.text = bind(lambda _o: tr("~N~ame"), yielding=True)   # follows the language
caption.text = "~T~itle"                                    # allowed: replaces it
```

Mwonekano wa wijeti huandikwa kwa `inline_style` au `merge_style()`; `style` yake ni thamani iliyokokotolewa (computed) na haiwezi kuwekewa thamani.

## Athari ziko katika `mounted()`

[`effect`](../../reference/navkit/reactive.md#effect) huendesha kitendakazi sasa na tena kila kile ilichosoma kinapobadilika. Kuondoa wijeti huondoa athari zake, kwa hiyo wijeti inayoweza kuondolewa na kurudishwa (kila kisanduku cha mazungumzo, kila dirisha) huzitangaza katika [`mounted()`](../../reference/navkit/widget.md#widgetmounted), inayoendeshwa kila inapoambatishwa. Achilia chochote kilicho nje ya grafu tendaji (kipima muda, mchakato) katika [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting).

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

Nje ya kitanzi kinachoendeshwa, ita `settle()` kutoka `navigator.testing` kati ya badiliko na kusoma kile athari ilichofanya.

## Kutafuta wijeti

Hakuna lugha ya maswali (query); mti ni atribuuti za kawaida.

```python
def find_all(widget, kind):
    """Every widget of class *kind* under *widget*."""
    for child in widget.children:
        if isinstance(child, kind):
            yield child
        yield from find_all(child, kind)
```

| Kufikia | Tumia |
|---|---|
| mtoto wa markup | `id` yake kama atribuuti: `dialog.ok`, `field.entry` |
| mti | `widget.children`, `widget.parent` |
| programu | `widget.application` (None hadi iambatishwe) |
| kilicho na kibodi | `app.focused` |
| kisanduku cha mazungumzo au menyu iliyo juu | `app.modal` |
| madirisha | `desktop.windows()`, `desktop.active_window` |
| vidhibiti vya kisanduku cha mazungumzo | `dialog.controls()` |

`Widget.name` ndicho kiteuzi cha `#name` katika laha ya mitindo hulinganisha; si kitambulisho (id).

## Lengo

[`focus()`](../../reference/navkit/widget.md#widgetfocus) huipa wijeti kibodi na hujibu kama iliweza: lazima iwe na `can_focus`, ionekane, isiwe imezimwa, iwe imeambatishwa, na iwe ndani ya kisanduku cha mazungumzo kilicho juu ikiwa kipo. `app.focus_next()` na `app.focus_next(reverse=True)` ni Tab na Shift+Tab.

**Hamisha lengo katika mwito uleule unaobadilisha kinachoonyeshwa**, kamwe si kutoka kwenye athari, ambayo huendeshwa tu baada ya kundi zima la matukio:

```python
from navkit.widget import Widget


class Pages(Widget):
    def show_page(self, page: Widget, first: Widget) -> None:
        for child in self.children:
            child.visible = child is page
        first.focus()            # here, in this call
```

Kisanduku cha mazungumzo au dirisha husema ni kidhibiti kipi hupata kibodi kwanza kwa `first_focus`, katika markup au kama hoja ya neno muhimu.

## Kuondoa

`parent.remove(child)` humwondoa (unmount) mtoto na kila kitu chini yake, huendesha `unmounting()` zao, huondoa athari zao na huacha lengo ikiwa lilikuwa ndani. Wijeti inaweza kuongezwa tena baadaye.

```python
from navkit.widget import Widget

root = Widget(width=80, height=24)
note = Widget(parent=root)
root.remove(note)
assert note.parent is None
root.add(note)                    # back again; mounted() runs again
```

## Kufunga madirisha na visanduku vya mazungumzo

```python
async def finish(dialog, window) -> None:
    dialog.close("done")          # execute() answers "done"
    dialog.close()                # ... or None, a cancel
    window.request_close()        # as the close icon: asks first if must_ask()
    window.close()                # at once
```

Kamwe usiondoe kisanduku cha mazungumzo au dirisha kutoka kwa mzazi wake kwa mkono: `close()` pia hujibu yeyote anayeisubiri na huamilisha dirisha linalofuata.

## Kuanzisha visanduku vya mazungumzo kutoka kwa vishughulikiaji

Kishughulikiaji kinachosubiri (await) kisanduku cha mazungumzo hugandisha programu: kinashikilia kitanzi ambacho kingechora kisanduku na kupeleka vitufe vyake. Anzisha kazi kwa `spawn` na urudi:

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

`spawn` huhitaji programu inayoendeshwa; hutupa hitilafu kwenye wijeti ambayo haijaambatishwa kwenye programu.
