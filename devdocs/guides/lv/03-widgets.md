<!-- source: 80b88576cd08 -->
# Logrīki

[`Widget`](../../reference/navkit/widget.md#widget) ir taisnstūris kokā. Tas zīmē savas šūnas, var saņemt
tastatūru un saņem uz to vērstos peles notikumus. Viss ekrānā, sākot ar paneļa rindas rāmi un beidzot ar visu
darbvirsmu, ir logrīks.

## Ģeometrija

`x`, `y`, `width` un `height` ir reaktīvi un **relatīvi pret vecāku**. Sakne atrodas ekrāna sākumpunktā.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Lietotne pie katras izmēra maiņas izsauc saknei [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout).
Pēc noklusējuma logrīks aizņem visu laukumu un nodod to saviem bērniem, apejot katru malu, kurai ir piesaiste. Tāpēc
**no Python novietots logrīks savas malas piesaista**, nevis piešķir, citādi pirmais izkārtojums to padara tikpat
lielu kā vecāku:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) un
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) ir saīsinājumi [piesaistēm](04-reactive.md); jebkura
cita forma ir jūsu paša `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Iezīmēšanā ģeometriju raksta kā īpašības un `anchors:`, un tā visa ir piesaistīta.

## Zīmēšana

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) zīmē logrīku, bet ne tā bērnus.
[`Surface`](../../reference/navkit/screen.md#surface) aptver tieši logrīku, tāpēc zīmējiet no `0, 0`; ārpus tā
nekam nevar piekļūt.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) aizpilda taisnstūri.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) zīmē vienu virkni
  un atgriež izmantoto šūnu skaitu.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) zīmē vienu virkni vairākos
  stilos, kas doti kā pāri `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) zīmē rāmi.

**Zīmējiet tekstu ar `draw_text`/`draw_runs`, nekad pa vienai šūnai.** Tie izkārto ivritu un arābu valodu, platās
rakstzīmes un kombinējamās zīmes un tiek spoguļoti ekrānā no labās uz kreiso. Paraksts ar izceltu burtu ir viens
`draw_runs` izsaukums:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Krāsas nāk no stila lapas: `self.style` logrīkam, `self.part_style("row", selected=True)` nosauktai daļai, ko tas
zīmē (skatiet [Stila lapas](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) zīmē pāri bērniem — rotājumiem, kam jāatrodas
virspusē.

## Koks

[`add(child)`](../../reference/navkit/widget.md#widgetadd) pievieno bērnu beigās un atgriež to; pēdējais bērns ir
virspusē. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) atvieno to un visu, kas zem tā. `parent` un
`children` ir tas, ko tie saka.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Bērnam vecāku var norādīt arī konstruktorā: `Label(parent=dialog)`.

## Dzīves cikls: `mounted()` un `unmounting()`

Logrīks ir *piemontēts*, kamēr tas atrodas lietotnes kokā
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) tiek izsaukts, kad tas pievienojas (vecāki vispirms);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) — tieši pirms tas aiziet (bērni vispirms). Abas ir
parastas sinhronas metodes.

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

Arī efekti tiek veidoti metodē `mounted()`; `remove()` tos likvidē (skatiet [Reaktīvas vērtības](04-reactive.md)).

## Fokuss

Taustiņi nonāk [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Logrīks, kas tos
vēlas, iestata `can_focus = True` un pārņem tastatūru ar [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) pārvietojas pa tabulēšanas secību (redzami,
fokusējami logrīki koka secībā).

Taustiņš vispirms nonāk fokusētajā logrīkā, tad katrā tā priekštecī, līdz kāds apstrādātājs atgriež `True`. Ja nekas
nav fokusā, tas sasniedz tikai sakni.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Iestatiet `can_focus` metodē `__init__` vai iezīmēšanā, nekad kā parastu klases atribūtu: tas aizēnotu reaktīvo.

## Taustiņi un pele

`on_key` saņem [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` ir viss taustiņš (`"ctrl+shift+f6"`),
`matches()` salīdzina ar specifikācijām, `char` ir ierakstītais teksts, `is_printable` saka, vai to ievietot.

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

`on_mouse_click` saņem [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) **paša logrīka
koordinātās**. Tas ir katrs peles ziņojums, ieskaitot kustības un ritenīti, tāpēc pārbaudiet `action` un `button`.
Dubultklikšķis pienāk kā `DoubleClickEvent` (`on_double_click`) pēc tā nospieduma; ielīmēšana — kā `PasteEvent`
(`on_paste`), kas tiek piedāvāts fokusa ceļam tāpat kā taustiņš.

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

Komandām piesaistīti taustiņi ir labāks rīks nekā garš `on_key`; skatiet
[Notikumi, komandas un taustiņi](05-events-commands-keys.md).

## Modāli logrīki un pārklājumi

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) pievieno logrīku kā saknes pēdējo
bērnu, virs visa pārējā. Logrīks ar `modal = True`, kamēr ir piemontēts, saņem visu ievadi: fokuss paliek tajā,
klikšķi ārpus tā nekur nenonāk, un lietotnes pašas taustiņu tabula paiet malā. Tā noņemšana atdod fokusu atpakaļ.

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

Dialogi, logi un izvēlnes ir veidoti uz šī pamata; navml `Dialog.execute()` pārklāj sevi un atbild, kad aizveras
([Dialogi un vadīklas](09-dialogs-and-controls.md)). Dialoga ģeometrijai jābūt piesaistītai tā paša iemesla dēļ kā
šeit uznirstošajam logam.

## Kursors

Termināļa kursors tiek rādīts tikai tur, kur to pieprasa kāds logrīks fokusa ceļā.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) atgriež `(x, y)` paša logrīka
koordinātās vai `None`. Tā formu nosaka stila īpašība [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
