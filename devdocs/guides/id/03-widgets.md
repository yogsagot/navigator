<!-- source: 80b88576cd08 -->
# Widget

Sebuah [`Widget`](../../reference/navkit/widget.md#widget) adalah persegi panjang di dalam sebuah pohon. Ia menggambar
sel-selnya sendiri, dapat mengambil papan ketik, dan menerima peristiwa mouse yang ditujukan kepadanya. Segala sesuatu
di layar, dari bingkai sebuah baris panel sampai seluruh desktop, adalah widget.

## Geometri

`x`, `y`, `width` dan `height` bersifat reaktif dan **relatif terhadap induknya**. Akar berada di titik asal layar.

```python
from navkit.widget import Widget

box = Widget(x=2, y=1, width=30, height=8, name="box")
```

Aplikasi memanggil [`layout(width, height)`](../../reference/navkit/widget.md#widgetlayout) pada akar setiap kali
ukuran berubah. Secara bawaan, widget mengambil seluruh area dan menyerahkannya kepada anak-anaknya, dengan melewati
sisi mana pun yang memiliki binding. Jadi **widget yang ditempatkan dari Python mengikat sisi-sisinya** alih-alih
menetapkannya, atau tata letak pertama akan membuatnya sebesar induknya:

```python
from navkit.reactive import bind

popup.pin_rect(10, 3, 40, 12)            # fixed rectangle
overlay.fill_parent()                    # follows the parent's size
status.height = bind(lambda w: 1)        # a size of its own ...
status.pin_edges(left=0, right=0, bottom=0)  # ... and insets from the parent's edges
```

[`pin_rect()`](../../reference/navkit/widget.md#widgetpin_rect),
[`fill_parent()`](../../reference/navkit/widget.md#widgetfill_parent) dan
[`pin_edges()`](../../reference/navkit/widget.md#widgetpin_edges) adalah singkatan untuk [binding](04-reactive.md);
bentuk lain apa pun adalah `bind()` buatan Anda sendiri:

```python
sidebar.width = bind(lambda w: w.parent.width // 3)
```

Dalam markup, geometri ditulis sebagai properti dan `anchors:`, dan semuanya terikat (bound).

## Menggambar

[`render(surface)`](../../reference/navkit/widget.md#widgetrender) menggambar widget, tetapi tidak anak-anaknya.
[`Surface`](../../reference/navkit/screen.md#surface) menutupi tepat widget itu, jadi gambarlah mulai dari `0, 0`;
tidak ada yang di luarnya dapat dijangkau.

```python
from navkit.screen import DOUBLE_BOX


class Frame(Widget):
    parts = ("title",)

    def render(self, surface):
        surface.draw_box(0, 0, self.width, self.height, self.style, charset=DOUBLE_BOX, fill=" ")
        caption = " Files "
        surface.draw_text((self.width - len(caption)) // 2, 0, caption, self.part_style("title"))
```

- [`fill(x, y, w, h, char, style)`](../../reference/navkit/screen.md#surfacefill) mengisi sebuah persegi panjang.
- [`draw_text(x, y, text, style, max_width)`](../../reference/navkit/screen.md#surfacedraw_text) menggambar satu
  string dan mengembalikan jumlah sel yang dipakai.
- [`draw_runs(x, y, runs, max_width)`](../../reference/navkit/screen.md#surfacedraw_runs) menggambar satu string dalam
  beberapa gaya, yang diberikan sebagai pasangan `(text, style)`.
- [`draw_box(x, y, w, h, style, charset=, fill=)`](../../reference/navkit/screen.md#surfacedraw_box) menggambar
  bingkai.

**Gambarlah teks dengan `draw_text`/`draw_runs`, jangan pernah sel demi sel.** Keduanya menata teks Ibrani dan Arab,
karakter lebar dan tanda gabung (combining marks), serta mencerminkannya pada layar kanan ke kiri. Keterangan dengan
huruf yang disorot adalah satu panggilan `draw_runs`:

```python
surface.draw_runs(1, 0, [("~", normal), ("C", hot), ("opy", normal)])
```

Warna berasal dari stylesheet: `self.style` untuk widget itu, `self.part_style("row", selected=True)` untuk bagian
(part) bernama yang digambarnya (lihat [Stylesheet](06-stylesheets.md)).
[`render_after()`](../../reference/navkit/widget.md#widgetrender_after) menggambar di atas anak-anaknya, untuk hiasan
yang harus berada paling atas.

## Pohon

[`add(child)`](../../reference/navkit/widget.md#widgetadd) menambahkan anak di akhir dan mengembalikannya; anak
terakhir berada paling atas. [`remove(child)`](../../reference/navkit/widget.md#widgetremove) melepaskannya beserta
semua yang ada di bawahnya. `parent` dan `children` adalah persis seperti namanya.

```python
window = desktop.add(Window())
desktop.raise_child(window)   # reorder; never remove and re-add to raise
desktop.remove(window)
```

Anak juga dapat diberi induknya di konstruktor: `Label(parent=dialog)`.

## Siklus hidup: `mounted()` dan `unmounting()`

Widget berstatus *terpasang* (mounted) selama ia berada di pohon sebuah aplikasi
([`is_mounted`](../../reference/navkit/widget.md#widgetis_mounted)).
[`mounted()`](../../reference/navkit/widget.md#widgetmounted) dipanggil begitu ia bergabung (induk lebih dulu);
[`unmounting()`](../../reference/navkit/widget.md#widgetunmounting) tepat sebelum ia pergi (anak lebih dulu). Keduanya
adalah metode sinkron biasa.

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

Efek juga dibuat di `mounted()`; `remove()` membuangnya (lihat [Nilai reaktif](04-reactive.md)).

## Fokus

Tombol diteruskan ke [`Application.focused`](../../reference/navkit/application.md#applicationfocused). Widget yang
menginginkannya menetapkan `can_focus = True` dan mengambil papan ketik dengan
[`focus()`](../../reference/navkit/widget.md#widgetfocus).
[`focus_next()`](../../reference/navkit/app/focus.md#focusfocus_next) berpindah menurut urutan tab (widget yang
terlihat dan dapat menerima fokus, dalam urutan pohon).

Tombol diteruskan lebih dulu ke widget yang memiliki fokus, lalu ke setiap leluhurnya, sampai sebuah handler
mengembalikan `True`. Jika tidak ada yang mendapat fokus, tombol hanya mencapai akar.

```python
field = dialog.add(InputLine())
field.can_focus = True        # InputLine already does this
field.focus()                 # False if it cannot take focus now
assert field.focused          # computed; also the :focused state in a stylesheet
```

Tetapkan `can_focus` di `__init__` atau dengan markup, jangan pernah sebagai atribut kelas biasa: itu akan menutupi
atribut reaktifnya.

## Tombol dan mouse

`on_key` menerima sebuah [`KeyEvent`](../../reference/navkit/events.md#keyevent): `name` adalah tombol lengkapnya
(`"ctrl+shift+f6"`), `matches()` membandingkan dengan spesifikasi tombol, `char` adalah teks yang diketik,
`is_printable` menyatakan apakah teks itu perlu disisipkan.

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

`on_mouse_click` menerima sebuah [`MouseClickEvent`](../../reference/navkit/events.md#mouseclickevent) dalam
**koordinat widget itu sendiri**. Ini mencakup setiap laporan mouse, termasuk gerakan dan roda, jadi periksalah
`action` dan `button`. Klik ganda tiba sebagai `DoubleClickEvent` (`on_double_click`) setelah penekanannya; tempelan
(paste) sebagai `PasteEvent` (`on_paste`), yang ditawarkan ke jalur fokus seperti tombol.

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

Tombol yang diikat ke perintah adalah alat yang lebih baik daripada `on_key` yang panjang; lihat [Peristiwa, perintah
dan tombol](05-events-commands-keys.md).

## Widget modal dan overlay

[`Application.overlay(widget)`](../../reference/navkit/app/focus.md#focusoverlay) menambahkan widget sebagai anak
terakhir akar, di atas segalanya. Widget dengan `modal = True` mengambil semua masukan selama terpasang: fokus tetap
di dalamnya, klik di luarnya tidak mencapai apa pun, dan tabel tombol milik aplikasi sendiri menyingkir. Melepasnya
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

Kotak dialog, jendela dan menu dibangun di atas ini; `Dialog.execute()` milik navml menampilkan dirinya sebagai
overlay dan menjawab ketika ditutup ([Kotak dialog dan kontrol](09-dialogs-and-controls.md)). Geometri kotak dialog
harus diikat (bound) karena alasan yang sama seperti popup di sini.

## Kursor

Kursor terminal hanya ditampilkan di tempat yang diminta oleh widget pada jalur fokus.
[`cursor_position()`](../../reference/navkit/widget.md#widgetcursor_position) mengembalikan `(x, y)` dalam koordinat
widget itu sendiri, atau `None`. Bentuknya adalah properti gaya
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
