<!-- source: 315cf2589486 -->
# Stylesheet

Warna tidak pernah ditulis di dalam kode. Widget menggambar dengan `self.style` atau `self.part_style(...)`, dan sebuah *stylesheet* (lembar gaya) `.nss` yang menentukan apa isinya. Bentuk bahasanya seperti CSS: selektor, kurung kurawal, dan kaskade menurut spesifisitas.

## Sebuah stylesheet

```nss
/* Variables first; a theme redefines them. */
$surface: blue;
$accent: light_cyan;

Panel { fg: $accent; bg: $surface }
Panel:focused { bold: true }
Panel::row:selected { fg: black; bg: cyan }
Panel:active::row:selected { bg: light_cyan }
Dialog Button.default { fg: white }
#clock { fg: yellow; bg: black }
MenuBar, KeyBar { fg: black; bg: cyan }
```

Deklarasi adalah field milik [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`, `underline`, `reverse`, `strike` -- atau properti yang dideklarasikan sebuah widget (lihat di bawah). Nilainya berupa literal:

| Jenis | Penulisan |
|---|---|
| warna bernama | `black` ... `light_gray`, `dark_gray` ... `white` (enam belas nama VGA) |
| indeks palet | `0` sampai `255` |
| true colour | `#0088ff`, `rgb(0, 136, 255)` |
| milik terminal sendiri | `default` (pada `fg` dan `bg`) |
| flag | `true`, `false` |
| variabel | `$name` |

Properti yang tidak dikenal, nilai yang tidak dapat dibaca, atau variabel yang belum didefinisikan adalah galat yang menyebutkan barisnya.

## Selektor

| Selektor | Cocok dengan |
|---|---|
| `Panel` | widget yang kelasnya, atau salah satu kelas dasarnya, bernama `Panel` |
| `.default` | widget yang memiliki kelas itu di `classes` |
| `:focused` | widget yang atributnya dengan nama itu bernilai benar (`focused`, `focus_within`, `hovered`, `inert`, atau atribut reaktif apa pun milik Anda) |
| `:not(.hidden)` | negasi dari sebuah selektor majemuk |
| `#clock` | widget yang `name`-nya `clock` |
| `Panel::row` | sebuah *bagian* (part) yang digambar widget, bukan widget |
| `Dialog Button`, `Dialog > Button` | keturunan, anak langsung |

Spesifisitasnya sama dengan CSS: nama, lalu kelas dan state, lalu tipe. Bila seri, aturan yang dimuat belakangan yang menang. Tidak ada `!important`.

`#name` cocok dengan [`Widget.name`](../../reference/navkit/widget.md#widgetname) yang reaktif, bukan dengan `id` di markup. Widget yang disebut sebuah aturan memerlukan `name: "clock"` di markup-nya.

## Kaskade

[`style`](../../reference/navkit/widget.md#widgetstyle) milik sebuah widget adalah nilai terhitung (computed), dengan urutan berikut:

1. style milik induknya (setiap field `Style` diwariskan),
2. aturan-aturan yang cocok,
3. [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) milik widget itu sendiri.

Widget yang tidak disebut sama sekali oleh stylesheet tampak seperti wadahnya. `style` tidak dapat diberi nilai; ubah gaya satu widget melalui inline style-nya, atau dengan memberinya sebuah kelas:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Hanya atribut reaktif yang memicu perubahan gaya: `:state` yang membaca atribut biasa hanya cocok sekali dan tidak pernah lagi.

## Bagian

Apa yang digambar widget tetapi bukan widget tersendiri -- baris-baris sebuah daftar, judul sebuah bingkai -- adalah bagian (part). Widget mendeklarasikan bagian-bagiannya dan meneruskan state-nya ketika menggambar.

<!-- test -->
```python
from navkit.application import Application
from navkit.reactive import reactive
from navkit.style import BLUE, CYAN, WHITE, YELLOW
from navkit.stylesheet import parse
from navkit.widget import Widget


class Names(Widget):
    parts = ("row",)
    items: tuple[str, ...] = reactive(())
    cursor: int = reactive(0)

    def render(self, surface):
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        for y, name in enumerate(self.items[: self.height]):
            style = self.part_style("row", selected=y == self.cursor, classes=[name.rsplit(".", 1)[-1]])
            surface.draw_text(0, y, name.ljust(self.width), style, self.width)


sheet = parse("""
Names { fg: white; bg: blue }
Names::row.py { fg: yellow }
Names::row:selected { bg: cyan }
""")
names = Names(width=20, height=5)
Application(names, stylesheet=sheet)  # attaching it to an application gives it the sheet
names.items = ("setup.py", "README.md")

assert names.style.fg == WHITE and names.style.bg == BLUE
assert names.part_style("row", selected=True, classes=["py"]).bg == CYAN
assert names.part_style("row", classes=["py"]).fg == YELLOW
```

- `part_style(part, *, classes=(), **states)` menerima kelas dan state bagian itu; hanya state yang bernilai benar yang dihitung.
- Bagian mewarisi style milik widget itu sendiri; state atau kelas milik widget dapat mempersempit sebuah bagian: `Panel:active::row`, `EditWindow.modified::title`.
- Nama bagian yang tidak dicantumkan widget di `parts` memunculkan eksepsi pada penggambaran pertama.
- Tentukan style sebuah bagian sekali per baris atau per frame, bukan per sel.

## Properti gaya

Pengaturan yang bukan warna -- bingkai, sekumpulan karakter -- adalah sebuah [`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) yang dideklarasikan pada widget yang membacanya. Nilai bawaannya menentukan tipenya; `values` membatasi sebuah kata kunci pada kosakata tertentu. Properti ini tidak diwariskan.

<!-- test -->
```python
from navkit.application import Application
from navkit.stylesheet import StyleProperty, parse
from navkit.widget import Widget


class Meter(Widget):
    meter_marks = StyleProperty("blocks", values=("blocks", "hashes"))

    def render(self, surface):
        mark = "#" if self.meter_marks == "hashes" else "█"
        surface.draw_text(0, 0, mark * 5, self.style)


meter = Meter(name="cpu")
Application(meter, stylesheet=parse("#cpu { meter_marks: hashes }"))
assert meter.meter_marks == "hashes"

other = Meter()
other.merge_style("meter_marks: blocks")
assert other.meter_marks == "blocks"
```

Membaca properti gaya memberikan jawaban kaskade; memberinya nilai memunculkan eksepsi. Stylesheet yang menyebut properti yang tidak dideklarasikan oleh widget mana pun yang sudah diimpor akan ditolak, jadi **stylesheet diurai setelah widget yang diberinya gaya diimpor**. `Widget.border` (`single`, `double`, ...) dan `Widget.caret` (bentuk kursor) dideklarasikan pada setiap widget.

## Di markup

Blok `style:` milik sebuah komponen adalah inline style-nya, dengan tata bahasa nilai milik stylesheet itu sendiri, termasuk variabel:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Memuat stylesheet dan tema

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) membaca satu stylesheet; [`read(*paths)`](../../reference/navkit/stylesheet.md#read) dan [`load(pairs)`](../../reference/navkit/stylesheet.md#load) menggabungkan beberapa secara berurutan. Variabel dari semuanya digabungkan lebih dulu, dan yang belakangan menang, sehingga sebuah tema adalah stylesheet berisi definisi variabel yang dimuat setelah aturan-aturannya.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Sebuah widget dapat membawa stylesheet sendiri di [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), yang kemudian mengatur widget itu dan subpohonnya, menggantikan stylesheet milik aplikasi.

Aturan-aturan Navigator ada di `navigator/styles/navigator.nss` (bersama `attributes.nss`); setiap tema di `navigator/styles/themes/` mendefinisikan variabel-variabelnya. `load_scheme(theme)` di `navigator/lib/appearance/scheme.py` mengimpor widget-widget lalu membaca semuanya secara berurutan:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` memilih salah satunya saat mulai dan `--list-themes` menyebutkan nama-namanya; palet milik pengguna dari Opsi > Warna dan tema yang disimpan berada di samping `navigator.ini`.
