<!-- source: 80b88576cd08 -->
# Vidcetlər

[`Widget`](../../reference/navkit/widget.md#widget) ağacdakı düzbucaqlıdır. O, öz xanalarını çəkir, klaviaturanı
götürə bilər və ona yönəlmiş siçan hadisələrini qəbul edir. Ekrandakı hər şey, panel sətrinin çərçivəsindən bütün
masaüstünə qədər, vidcetdir.

## Həndəsə

`x`, `y`, `width` və `height` reaktivdir və **valideynə nisbətəndir**. Kök ekranın başlanğıc nöqtəsində yerləşir.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Tətbiq hər ölçü dəyişikliyində kökdə [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout)
çağırır. Susmaya görə vidcet bütün sahəni tutur və onu uşaqlarına ötürür, bağlaması olan tərəfləri isə toxunulmaz
saxlayır. Buna görə **Python-dan yerləşdirilən vidcet tərəflərini bağlayır**, onlara qiymət mənimsətmir; əks halda
ilk yerləşmə onu valideyni qədər böyük edir:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) və
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) [bağlamalar](04-reactive.md) üçün qısaltmalardır;
hər başqa forma sizin öz `bind()`-inizdir:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Nişanlama dilində həndəsə xassələr və `anchors:` kimi yazılır və hamısı bağlanmış olur.

## Çəkmə

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) vidceti çəkir, onun uşaqlarını isə yox.
[`Surface`](../../reference/navkit/screen.md#surface) dəqiq vidcetin sahəsini əhatə edir, buna görə `0, 0`-dan
çəkin; kənardakı heç nəyə çatmaq olmur.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) düzbucaqlını doldurur.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) bir sətri çəkir və
  istifadə olunan xanaların sayını qaytarır.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) bir sətri `(text, style)`
  cütləri şəklində verilmiş bir neçə üslubda çəkir.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) çərçivə çəkir.

**Mətni `draw_text`/`draw_runs` ilə çəkin, heç vaxt xana-xana yox.** Onlar ivrit və ərəb dillərini, enli simvolları
və birləşən işarələri düzgün yerləşdirir və sağdan sola ekranda güzgü kimi əks etdirir. Vurğulanmış hərfli başlıq
bir `draw_runs` çağırışıdır:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Rənglər üslub cədvəlindən gəlir: vidcet üçün `self.style`, onun çəkdiyi adlı hissə üçün
`self.part_style("row", selected=True)` (bax: [Üslub cədvəlləri](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) uşaqların üstündən çəkir; bu, yuxarıda
durmalı olan bəzək üçündür.

## Ağac

[`add(child)`](../../reference/navkit/widget.md#widgetadd) uşağı sona əlavə edir və onu qaytarır; sonuncu uşaq ən
üstdədir. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) onu və altındakı hər şeyi ayırır.
`parent` və `children` adlarının dediyi şeydir.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Uşağa valideyni konstruktorda da verilə bilər: `Label(parent=dialog)`.

## Həyat dövrü: `mounted()` və `unmounting()`

Vidcet tətbiqin ağacında olduğu müddətdə *ağaca qoşulmuş* (mounted) sayılır
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) o, ağaca qoşulan kimi çağırılır (əvvəlcə valideynlər);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) isə ağacdan ayrılmazdan (unmount) bir az əvvəl
(əvvəlcə uşaqlar). Hər ikisi adi sinxron metoddur.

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

Effektlər də `mounted()`-də yaradılır; `remove()` onları ləğv edir (bax: [Reaktiv qiymətlər](04-reactive.md)).

## Fokus

Düymələr [`Application.focused`](../../reference/navkit/application.md#applicationfocused)-a gedir. Onları istəyən
vidcet `can_focus = True` təyin edir və klaviaturanı [`focus()`](../../reference/navkit/widget.md#widgetfocus) ilə
götürür. [`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) Tab sırası ilə irəliləyir (ağac
sırasında görünən, fokuslana bilən vidcetlər).

Düymə əvvəlcə fokusdakı vidcetə, sonra emaledicilərdən biri `True` qaytarana qədər onun hər bir əcdadına gedir. Heç
nə fokusda deyilsə, yalnız kökə çatır.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

`can_focus`-u `__init__`-də və ya nişanlama ilə təyin edin, heç vaxt adi sinif atributu kimi yox: o, reaktiv
atributu kölgədə qoyardı.

## Düymələr və siçan

`on_key` [`KeyEvent`](../../reference/navkit/events.md#keyevent) alır: `name` bütöv düymədir (`"ctrl+shift+f6"`),
`matches()` spesifikasiyalarla müqayisə edir, `char` yazılmış mətndir, `is_printable` onun daxil edilib-edilməyəcəyini
bildirir.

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

`on_mouse_click` [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) alır, **vidcetin öz
koordinatlarında**. Bu, hərəkətlər və təkər daxil olmaqla siçanın hər bildirişidir, buna görə `action` və `button`-u
yoxlayın. İkiqat klik basılmadan sonra `DoubleClickEvent` (`on_double_click`) kimi gəlir; yapışdırma isə
`PasteEvent` (`on_paste`) kimi, düymə kimi fokus yolu boyunca təklif olunur.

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

Uzun `on_key`-dən daha yaxşı alət əmrlərə təyin olunmuş düymələrdir; bax:
[Hadisələr, əmrlər və düymələr](05-events-commands-keys.md).

## Modal vidcetlər və örtüklər

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) vidceti kökün sonuncu uşağı kimi,
hər şeyin üstünə əlavə edir. `modal = True` olan vidcet ağaca qoşulu olduğu müddətdə bütün daxiletməni götürür:
fokus onun içində qalır, kənardakı kliklər heç yerə çatmır, tətbiqin öz düymə cədvəli isə kənara çəkilir. Onu
silmək fokusu geri qaytarır.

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

Dialoqlar, pəncərələr və menyular bunun üzərində qurulub; navml-in `Dialog.execute()` metodu özünü örtük kimi
göstərir və bağlananda cavab verir ([Dialoqlar və idarəetmə elementləri](09-dialogs-and-controls.md)). Dialoqun
həndəsəsi buradakı popup-ın həndəsəsi ilə eyni səbəbdən bağlanmalıdır.

## Kursor

Terminalın kursoru yalnız fokus yolundakı vidcetin istədiyi yerdə göstərilir.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) vidcetin öz koordinatlarında `(x, y)`
və ya `None` qaytarır. Onun forması [`caret`](../../reference/navkit/widget.md#widgetcaret) üslub xassəsidir.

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
