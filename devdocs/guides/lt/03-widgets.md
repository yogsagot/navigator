<!-- source: 80b88576cd08 -->
# Valdikliai

[`Widget`](../../reference/navkit/widget.md#widget) yra stačiakampis medyje. Jis pats piešia savo langelius, gali
perimti klaviatūrą ir gauna į jį nukreiptus pelės įvykius. Viskas ekrane, nuo skydelio eilutės rėmelio iki viso
darbalaukio, yra valdiklis.

## Geometrija

`x`, `y`, `width` ir `height` yra reaktyvūs ir **santykiniai tėvo atžvilgiu**. Šaknis yra ekrano pradžios taške.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Programa kiekvieną kartą pasikeitus dydžiui iškviečia šakniai
[`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout). Pagal numatymą valdiklis užima visą plotą
ir perduoda jį vaikams, aplenkdamas kiekvieną kraštinę, kuri turi susiejimą. Todėl **iš Python padėtas valdiklis
susieja savo kraštines**, užuot joms priskyręs reikšmes, kitaip pirmasis išdėstymas padarys jį tokio pat dydžio
kaip tėvas:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) ir
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) yra [susiejimų](04-reactive.md) santrumpos; bet
kokia kita forma yra jūsų pačių `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Žymėjime geometrija rašoma kaip savybės ir `anchors:`, ir visa ji susieta.

## Piešimas

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) piešia valdiklį, bet ne jo vaikus.
[`Surface`](../../reference/navkit/screen.md#surface) dengia lygiai valdiklį, todėl pieškite nuo `0, 0`; nieko už jo
ribų pasiekti negalima.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) užpildo stačiakampį.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) piešia vieną eilutę
  ir grąžina panaudotų langelių skaičių.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) piešia vieną eilutę keliais
  stiliais, pateiktais kaip poros `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) piešia rėmelį.

**Tekstą pieškite su `draw_text`/`draw_runs`, niekada ne po vieną langelį.** Jie išdėsto hebrajų ir arabų raštą,
plačiuosius simbolius ir jungiamuosius ženklus, o ekrane iš dešinės į kairę rodo juos veidrodiškai. Antraštė su
paryškinta raide piešiama vienu `draw_runs` kvietimu:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Spalvos imamos iš stilių lapo: `self.style` -- valdikliui, `self.part_style("row", selected=True)` -- jo piešiamai
pavadintai daliai (žr. [Stilių lapai](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) piešia virš vaikų -- dekoracijoms, kurios turi
būti viršuje.

## Medis

[`add(child)`](../../reference/navkit/widget.md#widgetadd) prideda vaiką į galą ir jį grąžina; paskutinis vaikas yra
viršuje. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) atskiria jį ir viską, kas po juo. `parent` ir
`children` yra tai, ką sako jų pavadinimai.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Vaikui tėvą galima nurodyti ir konstruktoriuje: `Label(parent=dialog)`.

## Gyvavimo ciklas: `mounted()` ir `unmounting()`

Valdiklis yra *prijungtas*, kol jis yra programos medyje
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) iškviečiamas jam prisijungus (pirma tėvams);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) -- prieš pat jam išeinant (pirma vaikams). Abu yra
paprasti sinchroniniai metodai.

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

Efektai taip pat kuriami `mounted()`; `remove()` juos sunaikina (žr. [Reaktyviosios reikšmės](04-reactive.md)).

## Fokusas

Klavišai patenka į [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Valdiklis,
kuris jų nori, nustato `can_focus = True` ir perima klaviatūrą metodu
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) pereina perėjimo (Tab) tvarka (matomi,
fokusuojami valdikliai medžio tvarka).

Klavišas pirmiausia patenka į fokusuotą valdiklį, tada į kiekvieną jo protėvį, kol kuri nors apdorojimo funkcija
grąžina `True`. Kai niekas neturi fokuso, jis pasiekia tik šaknį.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` nustatykite `__init__` arba žymėjime, niekada ne kaip paprastą klasės atributą: jis paslėptų reaktyvųjį.

## Klavišai ir pelė

`on_key` gauna [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` yra visas klavišas (`"ctrl+shift+f6"`),
`matches()` lygina su specifikacijomis, `char` yra įvestas tekstas, `is_printable` sako, ar jį įterpti.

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

`on_mouse_click` gauna [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) **paties valdiklio
koordinatėmis**. Tai kiekvienas pelės pranešimas, įskaitant judesius ir ratuką, todėl tikrinkite `action` ir
`button`. Dvigubas spustelėjimas ateina kaip `DoubleClickEvent` (`on_double_click`) po jo paspaudimo; įklijavimas --
kaip `PasteEvent` (`on_paste`), siūlomas fokuso keliui kaip klavišas.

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

Su komandomis susieti klavišai yra geresnė priemonė nei ilgas `on_key`; žr.
[Įvykiai, komandos ir klavišai](05-events-commands-keys.md).

## Modaliniai valdikliai ir perdangos

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) prideda valdiklį kaip paskutinį
šaknies vaiką, virš visko. Valdiklis su `modal = True`, kol yra prijungtas, perima visą įvestį: fokusas lieka jo
viduje, spustelėjimai už jo nieko nepasiekia, o pačios programos klavišų lentelė pasitraukia. Jį pašalinus, fokusas
grąžinamas.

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

Dialogo langai, langai ir meniu sukurti šiuo pagrindu; navml `Dialog.execute()` uždeda save kaip perdangą ir
atsako, kai užsidaro ([Dialogo langai ir valdymo elementai](09-dialogs-and-controls.md)). Dialogo lango geometrija
turi būti susieta dėl tos pačios priežasties kaip ir šio iššokančiojo lango.

## Žymeklis

Terminalo žymeklis rodomas tik ten, kur jo prašo valdiklis fokuso kelyje.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) grąžina `(x, y)` paties valdiklio
koordinatėmis arba `None`. Jo formą nusako stiliaus savybė [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
