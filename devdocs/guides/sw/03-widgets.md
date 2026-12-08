<!-- source: 80b88576cd08 -->
# Wijeti

[`Widget`](../../reference/navkit/widget.md#widget) ni mstatili ndani ya mti. Huchora seli zake mwenyewe, inaweza
kuchukua kibodi, na hupokea matukio ya kipanya yanayoilenga. Kila kitu kilicho kwenye skrini, kuanzia fremu ya safu
ya paneli hadi eneo-kazi zima, ni wijeti.

## Jiometri

`x`, `y`, `width` na `height` ni tendaji na **zinahusiana na mzazi**. Mzizi hukaa kwenye asili ya skrini.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Programu huita [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) kwenye mzizi kila ukubwa
unapobadilika. Kwa chaguo-msingi wijeti huchukua eneo lote na kulikabidhi kwa watoto wake, ikiepuka upande wowote
ulio na ufungaji (binding). Kwa hivyo **wijeti iliyowekwa kutoka Python hufunga pande zake** badala ya kuzigawia
thamani, la sivyo muundo (layout) wa kwanza huifanya kubwa kama mzazi wake:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) na
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) ni njia fupi za [ufungaji](04-reactive.md); umbo
lingine lolote ni `bind()` yako mwenyewe:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Katika markup, jiometri huandikwa kama sifa (properties) na `anchors:`, na yote hufungwa.

## Kuchora

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) huchora wijeti lakini si watoto wake.
[`Surface`](../../reference/navkit/screen.md#surface) hufunika wijeti hasa, kwa hivyo chora kuanzia `0, 0`; hakuna
kilicho nje kinachoweza kufikiwa.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) hujaza mstatili.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) huchora mfuatano
  mmoja na hurudisha seli zilizotumika.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) huchora mfuatano mmoja kwa
  mitindo kadhaa, uliotolewa kama jozi za `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) huchora fremu.

**Chora maandishi kwa `draw_text`/`draw_runs`, kamwe si seli moja kwa wakati.** Hupanga Kiebrania na Kiarabu,
herufi pana na alama za kuunganisha, na huakisi kwenye skrini ya kulia kwenda kushoto. Maelezo (caption) yenye
herufi iliyoangaziwa ni mwito mmoja wa `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Rangi hutoka kwenye laha ya mitindo: `self.style` kwa wijeti, `self.part_style("row", selected=True)` kwa sehemu
yenye jina inayoichora (tazama [Laha za mitindo](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) huchora juu ya watoto, kwa mapambo ambayo
lazima yakae juu.

## Mti

[`add(child)`](../../reference/navkit/widget.md#widgetadd) huongeza mtoto mwishoni na kumrudisha; mtoto wa mwisho
yuko juu. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) humtenganisha pamoja na kila kitu chini
yake. `parent` na `children` ni kile yanachosema.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Mtoto anaweza pia kupewa mzazi wake katika mjenzi (constructor): `Label(parent=dialog)`.

## Mzunguko wa maisha: `mounted()` na `unmounting()`

Wijeti *imepachikwa* (mounted) ikiwa ndani ya mti wa programu
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) huitwa mara inapojiunga (wazazi kwanza);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) kabla tu ya kuondoka (watoto kwanza). Zote mbili
ni mbinu za kawaida zinazolingana (synchronous).

```python
class Clock(Widget):
    def mounted(self):
        # The application, the stylesheet and the size are all there now.
        self._timer = self.application.call_every(1, self._tick)

    def unmounting(self):
        # Release what the reactive layer does not own: timers, processes, files.
        self._timer.cancel()

    async def _tick(self):
        self.invalidate()
```

Athari pia huundwa katika `mounted()`; `remove()` huziondoa (tazama [Thamani tendaji](04-reactive.md)).

## Lengo

Vitufe huenda kwa [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Wijeti
inayovitaka huweka `can_focus = True` na huchukua kibodi kwa
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) husogea kufuata mpangilio wa Tab (wijeti
zinazoonekana na zinazoweza kulengwa, kwa mpangilio wa mti).

Kitufe huenda kwanza kwa wijeti inayolengwa, kisha kwa kila mmoja wa mababu zake, hadi kishughulikiaji kirudishe
`True`. Ikiwa hakuna kinacholengwa, hufika kwa mzizi tu.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Weka `can_focus` katika `__init__` au kwa markup, kamwe si kama atribuuti ya kawaida ya darasa: hiyo ingeifunika ile
tendaji.

## Vitufe na kipanya

`on_key` hupokea [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` ni kitufe kizima
(`"ctrl+shift+f6"`), `matches()` hulinganisha na maelezo ya vitufe, `char` ni maandishi yaliyochapwa, `is_printable`
husema kama yaingizwe.

```python
async def on_key(self, event):
    if event.matches("ctrl+y"):
        self.delete_line()
    elif event.is_printable:
        self.insert(event.char)
    else:
        return False  # not ours: let the ancestors have it
    return True
```

`on_mouse_click` hupokea [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) katika **viwianishi
vya wijeti yenyewe**. Ni kila ripoti ya kipanya, ikiwemo misogeo na gurudumu, kwa hivyo kagua `action` na `button`.
Mbofyo wa mara mbili hufika kama `DoubleClickEvent` (`on_double_click`) baada ya mbonyezo wake; ubandikaji kama
`PasteEvent` (`on_paste`), unaotolewa kwa njia ya lengo kama kitufe.

```python
async def on_mouse_click(self, event):
    if event.button == "left" and event.action == "press":
        self.cursor = event.y
        return True
    if event.is_wheel:
        self.scroll(-3 if event.button == "wheel_up" else 3)
        return True
    return False
```

Vitufe vilivyofungwa kwa amri ni zana bora kuliko `on_key` ndefu; tazama
[Matukio, amri na vitufe](05-events-commands-keys.md).

## Wijeti za modal na zinazowekwa juu

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) huongeza wijeti kama mtoto wa
mwisho wa mzizi, juu ya kila kitu. Wijeti yenye `modal = True` huchukua ingizo lote ikiwa imepachikwa: lengo hubaki
ndani yake, mibofyo nje yake haifikii chochote, na jedwali la vitufe la programu yenyewe hukaa kando. Kuiondoa
hurudisha lengo.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Popup(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.modal = True
        self.can_focus = True

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, fill=" ")
        surface.draw_text(2, 1, "Esc closes", self.style)

    async def on_key(self, event):
        if event.matches("escape"):
            self.parent.remove(self)
        return True  # a modal keeps every key


class Screen(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True
        self.seen = []

    async def on_key(self, event):
        self.seen.append(event.name)
        if event.matches("f2"):
            popup = Popup()
            popup.pin_rect(5, 2, 20, 3)  # bound, or it would fill the screen
            self.application.overlay(popup)
        return True


screen = Screen()
app = Application(screen, terminal=FakeTerminal(40, 10))
screen.focus()
modals = []
run_app(app, [
    KeyEvent("f2"),
    lambda app: modals.append(app.modal),
    KeyEvent("a", "a"),          # goes to the popup, not to the screen
    KeyEvent("escape"),
    KeyEvent("b", "b"),          # back to the screen
])
assert isinstance(modals[0], Popup)
assert screen.seen == ["f2", "b"]
assert app.focused is screen and app.modal is None
```

Visanduku vya mazungumzo, madirisha na menyu vimejengwa juu ya hili; `Dialog.execute()` ya navml hujiweka juu na
hujibu kinapofungwa ([Visanduku vya mazungumzo na vidhibiti](09-dialogs-and-controls.md)). Jiometri ya kisanduku cha
mazungumzo lazima ifungwe kwa sababu ile ile ya popup hapa.

## Kielekezi

Kielekezi cha kituo huonyeshwa tu pale ambapo wijeti iliyo kwenye njia ya lengo inakiomba.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) hurudisha `(x, y)` katika viwianishi
vya wijeti yenyewe, au `None`. Umbo lake ni sifa ya mtindo [`caret`](../../reference/navkit/widget.md#widgetcaret).

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.widget import Widget
from navigator.testing import FakeTerminal, run_app


class Line(Widget):
    text: str = reactive("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.can_focus = True

    def render(self, surface):
        surface.fill(0, 0, self.width, 1, " ", self.style)
        surface.draw_text(0, 0, self.text, self.style)

    def cursor_position(self):
        return (len(self.text), 0)

    async def on_key(self, event):
        if event.is_printable:
            self.text += event.char
            return True
        if event.matches("backspace"):
            self.text = self.text[:-1]
            return True
        return False


line = Line()
app = Application(line, terminal=FakeTerminal(20, 1))
line.focus()
run_app(app, [KeyEvent("h", "h"), KeyEvent("i", "i"), KeyEvent("x", "x"), KeyEvent("backspace")])
assert line.text == "hi"
assert line.cursor_position() == (2, 0)
```
