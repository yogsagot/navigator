<!-- source: 80b88576cd08 -->
# Widget

[`Widget`](../../reference/navkit/widget.md#widget) ialah sebuah segi empat dalam pepohon. Ia melukis selnya sendiri,
boleh mengambil papan kekunci, dan menerima peristiwa tetikus yang ditujukan kepadanya. Segala-galanya pada skrin,
daripada bingkai baris panel hingga seluruh desktop, ialah widget.

## Geometri

`x`, `y`, `width` dan `height` adalah reaktif dan **relatif kepada induk**. Akar terletak pada asalan skrin.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Aplikasi memanggil [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) pada akar setiap kali saiz
berubah. Secara lalai, widget mengambil seluruh kawasan dan menyerahkannya kepada anak-anaknya, dengan mengelak
mana-mana sisi yang mempunyai ikatan. Oleh itu, **widget yang diletakkan daripada Python mengikat sisinya** dan
bukannya memberikan nilai kepadanya, atau susun atur pertama akan menjadikannya sebesar induknya:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) dan
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) ialah singkatan untuk [ikatan](04-reactive.md);
sebarang bentuk lain ialah `bind()` anda sendiri:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Dalam penanda, geometri ditulis sebagai sifat dan `anchors:`, dan semuanya terikat.

## Melukis

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) melukis widget itu tetapi bukan anak-anaknya.
[`Surface`](../../reference/navkit/screen.md#surface) meliputi widget itu dengan tepat, jadi lukislah dari `0, 0`;
tiada apa-apa di luarnya boleh dicapai.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) mengisi sebuah segi empat.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) melukis satu rentetan
  dan memulangkan bilangan sel yang digunakan.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) melukis satu rentetan dalam
  beberapa gaya, diberikan sebagai pasangan `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) melukis bingkai.

**Lukis teks dengan `draw_text`/`draw_runs`, jangan sekali-kali satu sel demi satu sel.** Kedua-duanya menyusun atur
bahasa Ibrani dan Arab, aksara lebar dan tanda gabungan, serta mencerminkan pada skrin kanan-ke-kiri. Kapsyen dengan
huruf yang diserlahkan ialah satu panggilan `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Warna datang daripada helaian gaya: `self.style` untuk widget itu, `self.part_style("row", selected=True)` untuk
bahagian bernama yang dilukisnya (lihat [Helaian gaya](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) melukis di atas anak-anaknya, untuk hiasan yang
mesti berada di atas.

## Pepohon

[`add(child)`](../../reference/navkit/widget.md#widgetadd) menambah anak di hujung dan memulangkannya; anak terakhir
berada di atas. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) menanggalkannya bersama segala-galanya
di bawahnya. `parent` dan `children` ialah seperti namanya.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Anak juga boleh diberikan induknya dalam pembina: `Label(parent=dialog)`.

## Kitaran hayat: `mounted()` dan `unmounting()`

Widget dikatakan *dilekapkan* (mounted) selagi ia berada dalam pepohon sesebuah aplikasi
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) dipanggil sebaik sahaja ia menyertai pepohon (induk
dahulu); [`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) sejurus sebelum ia meninggalkannya (anak
dahulu). Kedua-duanya ialah kaedah segerak biasa.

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

Kesan juga dicipta dalam `mounted()`; `remove()` melupuskannya (lihat [Nilai reaktif](04-reactive.md)).

## Fokus

Kekunci pergi ke [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Widget yang mahukan
kekunci menetapkan `can_focus = True` dan mengambil papan kekunci dengan
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) bergerak mengikut tertib tab (widget yang
kelihatan dan boleh difokuskan, mengikut tertib pepohon).

Kekunci pergi ke widget yang difokuskan dahulu, kemudian kepada setiap leluhurnya, sehingga satu pengendali
memulangkan `True`. Apabila tiada apa-apa yang difokuskan, ia hanya sampai ke akar.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Tetapkan `can_focus` dalam `__init__` atau dengan penanda, jangan sekali-kali sebagai atribut kelas biasa: itu akan
membayangi atribut reaktifnya.

## Kekunci dan tetikus

`on_key` menerima [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` ialah keseluruhan kekunci
(`"ctrl+shift+f6"`), `matches()` membandingkannya dengan spesifikasi, `char` ialah teks yang ditaip, `is_printable`
menyatakan sama ada ia patut disisipkan.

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

`on_mouse_click` menerima [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) dalam **koordinat
widget itu sendiri**. Ia ialah setiap laporan tetikus, termasuk gerakan dan roda, jadi periksa `action` dan `button`.
Klik dua kali tiba sebagai `DoubleClickEvent` (`on_double_click`) selepas tekanannya; tampalan sebagai `PasteEvent`
(`on_paste`), yang ditawarkan kepada laluan fokus seperti kekunci.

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

Kekunci yang diikat kepada arahan ialah alat yang lebih baik daripada `on_key` yang panjang; lihat
[Peristiwa, arahan dan kekunci](05-events-commands-keys.md).

## Widget modal dan tindanan

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) menambah widget sebagai anak terakhir
akar, di atas segala-galanya. Widget dengan `modal = True` mengambil semua input selagi ia dilekapkan: fokus kekal di
dalamnya, klik di luarnya tidak sampai ke mana-mana, dan jadual kekunci aplikasi sendiri mengetepi. Membuangnya
mengembalikan fokus.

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

Kotak dialog, tetingkap dan menu dibina di atas ini; `Dialog.execute()` navml menindankan dirinya sendiri dan
menjawab apabila ia ditutup ([Kotak dialog dan kawalan](09-dialogs-and-controls.md)). Geometri kotak dialog mesti
diikat atas sebab yang sama seperti tetingkap timbul di sini.

## Kursor

Kursor terminal hanya ditunjukkan di tempat widget pada laluan fokus memintanya.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) memulangkan `(x, y)` dalam koordinat
widget itu sendiri, atau `None`. Bentuknya ialah sifat gaya [`caret`](../../reference/navkit/widget.md#widgetcaret).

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
