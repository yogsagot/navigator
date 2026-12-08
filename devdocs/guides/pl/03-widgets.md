<!-- source: 80b88576cd08 -->
# Widżety

[`Widget`](../../reference/navkit/widget.md#widget) to prostokąt w drzewie. Sam rysuje swoje komórki, może przejąć
klawiaturę i otrzymuje skierowane do niego zdarzenia myszy. Wszystko na ekranie, od ramki wiersza panelu po cały
pulpit, jest widżetem.

## Geometria

`x`, `y`, `width` i `height` są reaktywne i **względne wobec rodzica**. Korzeń leży w początku układu współrzędnych
ekranu.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Aplikacja wywołuje [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) na korzeniu przy każdej
zmianie rozmiaru. Domyślnie widżet zajmuje cały obszar i przekazuje go swoim dzieciom, omijając każdy bok, który ma
wiązanie. Dlatego **widżet umieszczany z poziomu Pythona wiąże swoje boki** zamiast je przypisywać, bo inaczej
pierwszy układ zrobi go tak dużym jak rodzic:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) i
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) to skróty dla [wiązań](04-reactive.md); każdy inny
kształt to własne `bind()`:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

W znacznikach geometrię zapisuje się jako właściwości i `anchors:`, i cała jest wiązana.

## Rysowanie

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) rysuje widżet, ale nie jego dzieci.
[`Surface`](../../reference/navkit/screen.md#surface) obejmuje dokładnie widżet, więc rysuje się od `0, 0`; niczego
poza nim nie da się dosięgnąć.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) wypełnia prostokąt.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) rysuje jeden napis
  i zwraca liczbę zajętych komórek.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) rysuje jeden napis w kilku
  stylach, podanych jako pary `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) rysuje ramkę.

**Tekst rysuje się przez `draw_text`/`draw_runs`, nigdy komórka po komórce.** Te metody układają hebrajski i
arabski, znaki szerokie i znaki łączące, a na ekranie od prawej do lewej robią odbicie lustrzane. Podpis z wyróżnioną
literą to jedno wywołanie `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Kolory pochodzą z arkusza stylów: `self.style` dla widżetu, `self.part_style("row", selected=True)` dla nazwanej
części, którą widżet rysuje (zob. [Arkusze stylów](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) rysuje na dzieciach, dla dekoracji, która
musi leżeć na wierzchu.

## Drzewo

[`add(child)`](../../reference/navkit/widget.md#widgetadd) dołącza dziecko na końcu i je zwraca; ostatnie dziecko
leży na wierzchu. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) odłącza je wraz ze wszystkim, co
pod nim. `parent` i `children` znaczą to, co mówią.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Rodzica można też podać dziecku w konstruktorze: `Label(parent=dialog)`.

## Cykl życia: `mounted()` i `unmounting()`

Widżet jest *zamontowany*, dopóki znajduje się w drzewie aplikacji
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) jest wywoływane, gdy do niego dołączy (najpierw
rodzice); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) tuż przed jego opuszczeniem (najpierw
dzieci). Obie są zwykłymi metodami synchronicznymi.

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

Efekty także tworzy się w `mounted()`; `remove()` je usuwa (zob. [Wartości reaktywne](04-reactive.md)).

## Fokus

Klawisze trafiają do [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Widżet,
który ich chce, ustawia `can_focus = True` i przejmuje klawiaturę przez
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) przechodzi w kolejności tabulacji (widoczne
widżety mogące przyjąć fokus, w kolejności drzewa).

Klawisz trafia najpierw do widżetu z fokusem, potem do każdego z jego przodków, dopóki któraś procedura obsługi nie
zwróci `True`. Gdy nic nie ma fokusu, dociera tylko do korzenia.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus` ustawia się w `__init__` albo w znacznikach, nigdy jako zwykły atrybut klasy: przesłoniłby on atrybut
reaktywny.

## Klawisze i mysz

`on_key` dostaje [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` to cały klawisz
(`"ctrl+shift+f6"`), `matches()` porównuje ze specyfikacjami, `char` to wpisany tekst, a `is_printable` mówi, czy go
wstawić.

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

`on_mouse_click` dostaje [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) we **współrzędnych
samego widżetu**. Przychodzi każdy raport myszy, łącznie z ruchem i kółkiem, więc trzeba sprawdzić `action` i
`button`. Podwójne kliknięcie przychodzi jako `DoubleClickEvent` (`on_double_click`) po swoim naciśnięciu; wklejenie
jako `PasteEvent` (`on_paste`), oferowane ścieżce fokusu tak jak klawisz.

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

Klawisze przypisane do poleceń są lepszym narzędziem niż długie `on_key`; zob.
[Zdarzenia, polecenia i klawisze](05-events-commands-keys.md).

## Widżety modalne i nakładki

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) dodaje widżet jako ostatnie dziecko
korzenia, nad wszystkim innym. Widżet z `modal = True` przejmuje całe wejście, dopóki jest zamontowany: fokus zostaje
w nim, kliknięcia poza nim do niczego nie docierają, a własna tablica klawiszy aplikacji ustępuje. Usunięcie go
oddaje fokus z powrotem.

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

Na tym zbudowane są okna dialogowe, okna i menu; `Dialog.execute()` z navml nakłada się sam i odpowiada, gdy się
zamyka ([Okna dialogowe i kontrolki](09-dialogs-and-controls.md)). Geometria okna dialogowego musi być wiązana z tego
samego powodu co geometria okienka w tym przykładzie.

## Kursor

Kursor terminala jest pokazywany tylko tam, gdzie prosi o niego widżet na ścieżce fokusu.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) zwraca `(x, y)` we współrzędnych
samego widżetu albo `None`. Jego kształt określa właściwość stylu
[`caret`](../../reference/navkit/widget.md#widgetcaret).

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
