<!-- source: 315cf2589486 -->
# Helaian gaya

Warna tidak pernah ditulis dalam kod. Widget melukis dengan `self.style` atau `self.part_style(...)`, dan helaian gaya
`.nss` menyatakan apakah nilai-nilai itu. Bentuk bahasanya seperti CSS: pemilih (selector), kurungan kerinting, dan
lata (cascade) mengikut kekhususan.

## Sebuah helaian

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

Pengisytiharan ialah medan [`Style`](../../reference/navkit/style.md#style) -- `fg`, `bg`, `bold`, `dim`, `italic`,
`underline`, `reverse`, `strike` -- atau sifat yang diisytiharkan oleh widget (di bawah). Nilainya ialah literal:

| Jenis | Ejaan |
|---|---|
| warna bernama | `black` ... `light_gray`, `dark_gray` ... `white` (enam belas nama VGA) |
| indeks palet | `0` hingga `255` |
| warna sebenar (true colour) | `#0088ff`, `rgb(0, 136, 255)` |
| warna terminal sendiri | `default` (pada `fg` dan `bg`) |
| bendera | `true`, `false` |
| pemboleh ubah | `$name` |

Sifat yang tidak dikenali, nilai yang tidak dapat dibaca atau pemboleh ubah yang tidak ditakrifkan ialah ralat yang
menamakan barisnya.

## Pemilih

| Pemilih | Sepadan dengan |
|---|---|
| `Panel` | widget yang kelasnya, atau kelas asasnya, bernama `Panel` |
| `.default` | widget yang mempunyai kelas itu dalam `classes` |
| `:focused` | widget yang atributnya dengan nama itu bernilai benar (`focused`, `focus_within`, `hovered`, `inert`, atau mana-mana atribut reaktif anda sendiri) |
| `:not(.hidden)` | penafian sesuatu pemilih majmuk |
| `#clock` | widget yang `name`nya ialah `clock` |
| `Panel::row` | *bahagian* yang dilukis oleh widget, bukan widget |
| `Dialog Button`, `Dialog > Button` | keturunan, anak |

Kekhususan adalah seperti CSS: nama, kemudian kelas dan keadaan, kemudian jenis. Jika seri, peraturan yang dimuatkan
kemudian menang. Tiada `!important`.

`#name` sepadan dengan [`Widget.name`](../../reference/navkit/widget.md#widgetname) yang reaktif, bukan dengan `id`
dalam penanda. Widget yang dinamakan oleh sesuatu peraturan memerlukan `name: "clock"` dalam penandanya.

## Lata

[`style`](../../reference/navkit/widget.md#widgetstyle) sesebuah widget ialah nilai terkira, mengikut urutan ini:

1. gaya induknya (setiap medan `Style` diwarisi),
2. peraturan yang sepadan,
3. [`inline_style`](../../reference/navkit/widget.md#widgetinline_style) widget itu sendiri.

Widget yang tidak disebut langsung oleh helaian kelihatan seperti bekasnya. `style` tidak boleh diumpukkan; gayakan
semula satu widget melalui gaya sebarisnya, atau dengan menandakannya dengan sesuatu kelas:

```python
widget.merge_style("bg: red")        # overlays one property, keeps the rest
widget.inline_style = "fg: white; bold: true"  # replaces the inline style
widget.add_class("warning")          # matches .warning rules
widget.remove_class("warning")
```

Hanya atribut reaktif yang menggayakan semula: `:state` yang membaca atribut biasa sepadan sekali dan tidak lagi
selepas itu.

## Bahagian

Apa yang dilukis oleh widget yang bukan widget tersendiri -- baris senarai, tajuk bingkai -- ialah bahagian. Widget
itu mengisytiharkan bahagiannya dan menghantar keadaannya semasa melukis.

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

- `part_style(part, *, classes=(), **states)` menerima kelas dan keadaan bahagian itu; hanya keadaan yang bernilai
  benar dikira.
- Bahagian mewarisi daripada gaya widget itu sendiri; keadaan atau kelas widget itu sendiri boleh menyempitkan
  bahagian: `Panel:active::row`, `EditWindow.modified::title`.
- Nama bahagian yang tidak disenaraikan oleh widget dalam `parts` menimbulkan ralat pada lukisan pertama.
- Selesaikan gaya bahagian sekali bagi setiap baris atau bingkai, bukan bagi setiap sel.

## Sifat gaya

Tetapan yang bukan warna -- sempadan, satu set aksara -- ialah
[`StyleProperty`](../../reference/navkit/stylesheet.md#styleproperty) yang diisytiharkan pada widget yang membacanya.
Nilai lalainya memberikan jenisnya; `values` mengehadkan kata kunci kepada satu perbendaharaan kata. Sifat ini tidak
diwarisi.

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

Membaca sifat gaya memberikan jawapan lata; mengumpukkannya menimbulkan ralat. Helaian yang menamakan sifat yang tidak
diisytiharkan oleh mana-mana widget yang telah diimport ditolak, jadi **helaian dihuraikan selepas widget yang
digayakannya diimport**. `Widget.border` (`single`, `double`, ...) dan `Widget.caret` (bentuk kursor) diisytiharkan
pada setiap widget.

## Dalam penanda

Blok `style:` sesebuah komponen ialah gaya sebarisnya, dalam tatabahasa nilai helaian itu sendiri, termasuk pemboleh
ubah:

```nml
from navkit.widget import Widget

StatusLine(Widget):
    name: "status"
    style:
        fg: black
        bg: $accent
```

## Memuatkan helaian dan tema

[`parse(text)`](../../reference/navkit/stylesheet.md#parse) membaca satu helaian;
[`read(*paths)`](../../reference/navkit/stylesheet.md#read) dan [`load(pairs)`](../../reference/navkit/stylesheet.md#load)
menggabungkan beberapa helaian mengikut urutan. Pemboleh ubah daripada kesemuanya digabungkan dahulu, dan yang
kemudian menang, jadi tema ialah helaian takrifan pemboleh ubah yang dimuatkan selepas peraturan.

```python
from navkit.stylesheet import read

app.stylesheet = read("app.nss", "themes/dark.nss")  # reactive: the next frame repaints in the new colours
```

Widget boleh membawa helaiannya sendiri dalam [`stylesheet`](../../reference/navkit/widget.md#widgetstylesheet), yang
kemudian mengawal widget itu dan subpokoknya sebagai ganti helaian aplikasi.

Peraturan Navigator ialah `navigator/styles/navigator.nss` (bersama `attributes.nss`); setiap tema dalam
`navigator/styles/themes/` mentakrifkan pemboleh ubah. `load_scheme(theme)` dalam
`navigator/lib/appearance/scheme.py` mengimport widget dan membacanya mengikut urutan:

```python
from navigator.lib.appearance.scheme import load_scheme

app.stylesheet = load_scheme("nord")
```

`--theme NAME` memilih satu tema semasa permulaan dan `--list-themes` menamakan semuanya; palet pengguna daripada
*Pilihan > Warna* dan tema yang disimpan terletak bersebelahan `navigator.ini`.
