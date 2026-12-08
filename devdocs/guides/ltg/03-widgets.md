<!-- source: 80b88576cd08 -->
# Lūgreiki

[`Widget`](../../reference/navkit/widget.md#widget) (lūgreiks) ir taisnstyureis kūkā. Jis zeimej sovys šyuņys, var
pajimt klaviaturu i sajam peļs nūtykumus, kas ir vārsti iz jū. Vyss, kas ir ekranā, nu paneļa rindys ramis da vysai
dorbavērsmai, ir lūgreiks.

## Ģeometreja

`x`, `y`, `width` i `height` ir reaktivi i **relativi pret vacuoku**. Sakne atsarūn ekrana suokumpunktā.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Lītuotne kotrā lelumu maiņā izsauc saknei [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout).
Piec nūklusiejuma lūgreiks jem vysu laukumu i nūdūd jū sovim bārnim, apīdams kotru molu, kuram ir pīsaiste. Tuopēc
**nu Python nūvītuots lūgreiks sovus molus pīsaista**, na pīškiroj, citaižuok pyrmais izkuortuojums jū padora taidu
lelu kai juo vacuoks:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) i
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) ir saīsynuojumi [pīsaistem](04-reactive.md); kotra
cyta forma ir tovs poša `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Īzeimēšonā ģeometreju roksta kai eipašeibys i `anchors:`, i vysa tei ir pīsaisteita.

## Zeimēšona

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) zeimej lūgreiku, a na juo bārnus.
[`Surface`](../../reference/navkit/screen.md#surface) apjam tīši lūgreiku, tuopēc zeimej nu `0, 0`; nikam uorpus juo
navar tikt kluot.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) aizpylda taisnstyuri.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) zeimej vīnu
  virkni i atdūd izlītuotuos šyuņys.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) zeimej vīnu virkni
  vairuokūs stilūs, dūtūs kai puori `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) zeimej ramī.

**Zeimej tekstu ar `draw_text`/`draw_runs`, nikod pa vīnai šyunai.** Jī izkuorto ivritu i arabu, plotys zeimis i
kombinejamuos zeimis i atspūguļoj ekranā nu lobuos iz kreisū. Paroksts ar izceltu burtu ir vīns `draw_runs`
izsaukums:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Krosys nuok nu stilu lopys: `self.style` lūgreikam, `self.part_style("row", selected=True)` nūsauktai daļai, kuru jis
zeimej (verīs [Stilu lopys](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) zeimej viers bārnim -- rūtuojumim, kurim
juobyun viersā.

## Kūks

[`add(child)`](../../reference/navkit/widget.md#widgetadd) pīlīk bārnu i jū atdūd; pādejais bārns ir viersā.
[`remove(child)`](../../reference/navkit/widget.md#widgetremove) atvīnoj jū i vysu, kas ir zam juo. `parent` i
`children` ir tys, kū jī saka.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Bārnam vacuoku var nūdūt ari konstruktorā: `Label(parent=dialog)`.

## Dzeivis cikls: `mounted()` i `unmounting()`

Lūgreiks ir *montāts*, cikom jis ir lītuotnis kūkā
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) tiek izsaukts, kai tik jis pīsavīnoj (vacuoki pyrmī);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- tīši pyrms juo aizīšonys (bārni pyrmī). Obi ir
parostys sinhronys metodis.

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

Efektus ari radej `mounted()`; `remove()` jūs nūvuoc (verīs [Reaktivys vierteibys](04-reactive.md)).

## Fokuss

Taustini īt iz [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Lūgreiks, kuram
jūs vajag, nūstota `can_focus = True` i pajam klaviaturu ar [`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) puorīt pa tab kuortu (radzamī, fokusejamī
lūgreiki kūka kuortā).

Tausteņs vyspyrms īt iz fokusātū lūgreiku, tod iz kotru juo prīšguoji, cikom kaids apstruoduotuojs atdūd `True`. Ka
nikas nav fokusā, jis nūkļaun tikai saknē.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Nūstota `can_focus` `__init__` voi ar īzeimēšonu, nikod kai parostu klasis atributu: tys aizsagtu reaktivū.

## Taustini i pele

`on_key` sajam [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` ir vyss tausteņs (`"ctrl+shift+f6"`),
`matches()` saleidzynoj ar specifikacejom, `char` ir īraksteitais teksts, `is_printable` pasoka, voi tū īlikt.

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

`on_mouse_click` sajam [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) **poša lūgreika
koordinatuos**. Tys ir kotrs peļs ziņuojums, tymā skaitā kusteiba i ritynuošona, tuopēc puorbaud `action` i
`button`. Dubultklikšķs atnuok kai `DoubleClickEvent` (`on_double_click`) piec sova nūspīdīņa; īlīkšona -- kai
`PasteEvent` (`on_paste`), kū pīduovoj fokusa ceļam taipat kai tausteni.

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

Taustini, pīsaisteiti komandom, ir lobuoks reiks nakai gars `on_key`; verīs
[Nūtykumi, komandys i tausteni](05-events-commands-keys.md).

## Modali lūgreiki i puorkluojumi

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) pīlīk lūgreiku kai saknis pādejū
bārnu, viers vysa cyta. Lūgreiks ar `modal = True` jem vysu īvodu, cikom jis ir montāts: fokuss palīk juo vydā,
klikšķi uorpus juo nikur naaizīt, i lītuotnis pošys taustenu tabula pastuoj molā. Kod jū nūjem, fokuss atsagrīž.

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

Iz itū ir byuvāti dialogi, lūgi i izvieļnis; navml `Dialog.execute()` puorkluoj ar sevi i atbiļd, kod aiztaisuos
([Dialogi i vadeiklys](09-dialogs-and-controls.md)). Dialoga ģeometrejai juobyun pīsaisteitai tuo poša īmesla dēļ
kai itam izlecūšajam lūgreikam.

## Kursors

Terminala kursors tiek ruodeits tikai tur, kur jū prosa kaids lūgreiks fokusa ceļā.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) atdūd `(x, y)` poša lūgreika
koordinatuos voi `None`. Juo forma ir stila eipašeiba [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
