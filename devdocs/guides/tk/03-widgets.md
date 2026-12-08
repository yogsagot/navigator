<!-- source: 80b88576cd08 -->
# Widjetler

[`Widget`](../../reference/navkit/widget.md#widget) agaçdaky gönüburçlukdyr. Ol öz öýjüklerini çyzýar, klawiaturany
alyp biler we özüne gönükdirilen syçan wakalaryny kabul edýär. Ekrandaky her zat, panel setiriniň çarçuwasyndan tutup
tutuş iş stolyna çenli, widjetdir.

## Geometriýa

`x`, `y`, `width` we `height` reaktiwdir we **ene widjete görä** hasaplanýar. Kök ekranyň başlangyç nokadynda durýar.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Programma her ölçeg üýtgände köke [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) çagyrýar.
Adatça widjet tutuş meýdany alýar we ony çagalaryna berýär, baglamasy bolan islendik tarapy bolsa geçip gidýär.
Şonuň üçin **Python-dan ýerleşdirilen widjet öz taraplaryny baglaýar**, olara baha bermeýär, ýogsam ilkinji
ýerleşiş ony enesi ýaly uly edýär:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) we
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) [baglamalar](04-reactive.md) üçin gysga
ýazgylardyr; başga islendik görnüş siziň öz `bind()`-iňizdir:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Belgilemede geometriýa häsiýetler we `anchors:` bilen ýazylýar we onuň hemmesi baglanandyr.

## Çyzmak

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) widjeti çyzýar, ýöne onuň çagalaryny däl.
[`Surface`](../../reference/navkit/screen.md#surface) widjeti takyk örtýär, şonuň üçin `0, 0`-dan çyzyň; daşyndaky
zada ýetip bolmaýar.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) gönüburçlugy doldurýar.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) bir setiri çyzýar
  we ulanylan öýjükleri gaýtarýar.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) `(text, style)` jübütleri
  görnüşinde berlen birnäçe stilde bir setiri çyzýar.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) çarçuwa
  çyzýar.

**Teksti öýjükme-öýjük däl-de, `draw_text`/`draw_runs` bilen çyzyň.** Olar ýewreý we arap dilini, giň
nyşanlary we birleşýän belgileri ýerleşdirýär we sagdan çepe ekranda aýna şekilli öwürýär. Harpy ýagtylandyrylan ýazgy bir
`draw_runs` çagyryşydyr:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Reňkler stil tablisasyndan gelýär: widjet üçin `self.style`, onuň çyzýan atly bölegi üçin
`self.part_style("row", selected=True)` ([Stil tablisalary](06-stylesheets.md) serediň).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) çagalaryň üstünden çyzýar, iň ýokarda
durmaly bezeg üçin.

## Agaç

[`add(child)`](../../reference/navkit/widget.md#widgetadd) çagany ahyryna goşýar we gaýtarýar; soňky çaga iň
ýokarda durýar. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) ony we onuň aşagyndaky ähli zady
aýyrýar. `parent` we `children` atlarynyň aýdýan zadydyr.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Çaga enesini konstruktorda hem alyp biler: `Label(parent=dialog)`.

## Ýaşaýyş sikli: `mounted()` we `unmounting()`

Widjet programmanyň agajynda bolan wagty *goşulan* (mounted) ýagdaýdadyr
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) ol goşulanda çagyrylýar (ilki eneler);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) ol çykmazyndan biraz öň (ilki çagalar). Ikisi hem
ýönekeý sinhron metodlardyr.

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

Effektler hem `mounted()` içinde döredilýär; `remove()` olary ýok edýär ([Reaktiw bahalar](04-reactive.md)
serediň).

## Fokus

Düwmeler [`Application.focused`](../../reference/navkit/application.md#applicationfocused)-a gidýär. Olary isleýän
widjet `can_focus = True` goýýar we klawiaturany [`focus()`](../../reference/navkit/widget.md#widgetfocus) bilen
alýar. [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) Tab tertibi boýunça (agaç tertibindäki
görünýän, fokus alyp bilýän widjetler) geçýär.

Düwme ilki fokusdaky widjete, soňra işleýjileriň biri `True` gaýtarýança onuň ata widjetleriniň her birine gidýär. Hiç
zat fokusda bolmasa, ol diňe köke ýetýär.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus`-y `__init__` içinde ýa-da belgileme bilen goýuň, hiç haçan ýönekeý klas atributy hökmünde däl: ol
reaktiw atributy ýapardy.

## Düwmeler we syçan

`on_key` [`KeyEvent`](../../reference/navkit/events.md#keyevent) alýar: `name` tutuş düwme (`"ctrl+shift+f6"`),
`matches()` spesifikasiýalar bilen deňeşdirýär, `char` ýazylan tekst, `is_printable` ony goýmalydygyny aýdýar.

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

`on_mouse_click` [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent)-i **widjetiň öz
koordinatalarynda** alýar. Bu syçanyň her habary, hereketler we tigir hem şol sanda, şonuň üçin `action` we
`button` barlaň. Goşa basyş öz basyşyndan soň `DoubleClickEvent` (`on_double_click`) bolup gelýär; goýmak bolsa
`PasteEvent` (`on_paste`) bolup, düwme ýaly fokus ýoluna hödürlenýär.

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

Buýruklara baglanan düwmeler uzyn `on_key`-den gowy guraldyr;
[Wakalar, buýruklar we düwmeler](05-events-commands-keys.md) serediň.

## Modal widjetler we üstki gatlaklar

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) widjeti hemme zadyň üstünde
köküň soňky çagasy hökmünde goşýar. `modal = True` bolan widjet goşulan wagty ähli girizmäni alýar: fokus onuň
içinde galýar, daşyndaky basyşlar hiç zada ýetmeýär we programmanyň öz düwme tablisasy bir gyra çekilýär. Ony
aýyrmak fokusy yzyna berýär.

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

Dialog penjireleri, penjireler we menýular şunuň üstünde gurlan; navml-iň `Dialog.execute()`-i özüni üstki gatlak
edip goýýar we ýapylanda jogap berýär ([Dialog penjireleri we dolandyryş elementleri](09-dialogs-and-controls.md)).
Dialog penjiresiniň geometriýasy hem şu ýerdäki açylýan penjiräniňki bilen şol bir sebäpden baglanan bolmaly.

## Kursor

Terminalyň kursory diňe fokus ýolundaky widjetiň soran ýerinde görkezilýär.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) widjetiň öz koordinatalarynda
`(x, y)` ýa-da `None` gaýtarýar. Onuň görnüşi [`caret`](../../reference/navkit/widget.md#widgetcaret) stil
häsiýetidir.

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
