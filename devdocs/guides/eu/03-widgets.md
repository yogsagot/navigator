<!-- source: 80b88576cd08 -->
# Widgetak

[`Widget`](../../reference/navkit/widget.md#widget) bat zuhaitz bateko laukizuzen bat da. Bere gelaxkak margotzen
ditu, teklatua har dezake, eta hari zuzendutako saguaren gertaerak jasotzen ditu. Pantailako guztia, paneleko errenkada
baten markotik mahaigain osoraino, widget bat da.

## Geometria

`x`, `y`, `width` eta `height` erreaktiboak dira eta **gurasoarekiko erlatiboak**. Erroa pantailaren jatorrian dago.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Aplikazioak [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) deitzen du erroaren gainean
tamaina-aldaketa bakoitzean. Lehenespenez widget batek eremu osoa hartzen du eta bere umeei ematen die, lotura bat
duen alde oro saihestuz. Beraz, **Pythonetik kokatutako widget batek bere aldeak lotzen ditu** balioak esleitu
beharrean; bestela, lehen antolamenduak gurasoa bezain handi egiten du:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) eta
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) [loturen](04-reactive.md) laburdurak dira; beste
edozein forma zure `bind()` propio bat da:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Markaketan, geometria propietate gisa eta `anchors:` bidez idazten da, eta dena lotuta dago.

## Margotzea

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) metodoak widgeta margotzen du, baina ez haren
umeak. [`Surface`](../../reference/navkit/screen.md#surface) azalak widgeta zehazki estaltzen du, beraz margotu
`0, 0` puntutik abiatuta; kanpoko ezer ezin da iritsi.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) metodoak laukizuzen bat betetzen du.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) metodoak kate bat
  margotzen du eta erabilitako gelaxkak itzultzen ditu.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) metodoak kate bat hainbat
  estilotan margotzen du, `(text, style)` bikote gisa emanda.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) metodoak marko
  bat marrazten du.

**Margotu testua `draw_text`/`draw_runs` bidez, inoiz ez gelaxkaz gelaxka.** Hebreera eta arabiera, karaktere
zabalak eta marka konbinatzaileak antolatzen dituzte, eta eskuinetik ezkerrerako pantaila batean ispilatzen dute.
Letra nabarmendu bat duen epigrafe bat `draw_runs` dei bakarra da:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Koloreak estilo-orritik datoz: `self.style` widgetarentzat, `self.part_style("row", selected=True)` hark margotzen
duen zati izendun batentzat (ikus [Estilo-orriak](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) metodoak umeen gainean margotzen du, gainean
egon behar duen apaingarrirako.

## Zuhaitza

[`add(child)`](../../reference/navkit/widget.md#widgetadd) metodoak umea amaieran gehitzen du eta itzuli egiten du;
azken umea dago gainean. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) metodoak umea eta haren
azpiko guztia askatzen ditu. `parent` eta `children` izenek diotena dira.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Umeari gurasoa eraikitzailean ere eman dakioke: `Label(parent=dialog)`.

## Bizi-zikloa: `mounted()` eta `unmounting()`

Widget bat *muntatuta* dago aplikazio baten zuhaitzean dagoen bitartean
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) zuhaitzera batzen denean deitzen da (gurasoak lehenik);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) irten aurretik (umeak lehenik). Biak metodo
sinkrono arruntak dira.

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

Efektuak ere `mounted()` metodoan sortzen dira; `remove()` metodoak askatzen ditu (ikus
[Balio erreaktiboak](04-reactive.md)).

## Fokua

Teklak [`Application.focused`](../../reference/navkit/application.md#applicationfocused) widgetera doaz. Teklak nahi
dituen widget batek `can_focus = True` ezartzen du eta teklatua [`focus()`](../../reference/navkit/widget.md#widgetfocus)
bidez hartzen du. [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) metodoak tabulazio-ordenan
aurrera egiten du (widget ikusgai eta fokugarriak, zuhaitzaren ordenan).

Tekla bat lehenik fokuan dagoen widgetera doa, gero haren arbaso bakoitzera, kudeatzaile batek `True` itzuli arte.
Ezer fokuan ez dagoenean, erroa soilik iristen du.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Ezarri `can_focus` `__init__` metodoan edo markaketan, inoiz ez klase-atributu arrunt gisa: horrek erreaktiboa
estaliko luke.

## Teklak eta sagua

`on_key` metodoak [`KeyEvent`](../../reference/navkit/events.md#keyevent) bat jasotzen du: `name` tekla osoa da
(`"ctrl+shift+f6"`), `matches()` metodoak zehaztapenekin alderatzen du, `char` idatzitako testua da, eta
`is_printable` balioak txertatu behar den esaten du.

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

`on_mouse_click` metodoak [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) bat jasotzen du
**widgetaren beraren koordenatuetan**. Saguaren txosten oro da, mugimenduak eta gurpila barne, beraz egiaztatu
`action` eta `button`. Klik bikoitza `DoubleClickEvent` gisa iristen da (`on_double_click`) haren sakatzearen
ondoren; itsaste bat `PasteEvent` gisa (`on_paste`), fokuaren bideari tekla bat bezala eskainita.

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

Komandoei lotutako teklak `on_key` luze bat baino tresna hobea dira; ikus
[Gertaerak, komandoak eta teklak](05-events-commands-keys.md).

## Widget modalak eta gainjarriak

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) metodoak widget bat erroaren
azken ume gisa gehitzen du, guztiaren gainean. `modal = True` duen widget batek sarrera oro hartzen du muntatuta
dagoen bitartean: fokua haren barruan geratzen da, kanpoko klikek ez dute ezer iristen, eta aplikazioaren beraren
tekla-taula alde batera geratzen da. Kentzean, fokua itzuli egiten da.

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

Elkarrizketa-koadroak, leihoak eta menuak honen gainean eraikita daude; navml liburutegiko `Dialog.execute()` metodoak bere
burua gainjartzen du eta ixten denean erantzuten du ([Elkarrizketa-koadroak eta kontrolak](09-dialogs-and-controls.md)).
Elkarrizketa-koadro baten geometriak lotuta egon behar du, hemengo popuparenak bezala eta arrazoi beragatik.

## Kurtsorea

Terminalaren kurtsorea fokuaren bideko widget batek eskatzen duen lekuan soilik erakusten da.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) metodoak `(x, y)` itzultzen du
widgetaren beraren koordenatuetan, edo `None`. Haren forma
[`caret`](../../reference/navkit/widget.md#widgetcaret) estilo-propietatea da.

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
