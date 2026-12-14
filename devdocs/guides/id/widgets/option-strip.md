<!-- source: 0c7682ce2495 -->
# OptionStrip

Sebaris opsi sebuah jendela, masing-masing label pendek dalam kurung siku, menyala selama opsi itu aktif dan diubah
dengan klik, seperti milik editor dan penampil di bingkai bawahnya: `═[↩]═[¶]═`. Setiap item adalah sebuah perintah:
apakah item itu menyala adalah jawaban `checks` perintah itu, apakah item itu kelabu adalah jawaban `enables`-nya,
sehingga strip dan menu tidak pernah bisa berselisih.

![Jendela dengan strip opsi di bingkai bawahnya, Wrap menyala dan Hidden tidak](../../en/widgets/shots/option-strip.svg)

## Dalam markup

```nml
from navml.widgets.option_strip import OptionStrip
from navml.widgets.window import Window

#: A window with its options on the bottom frame, right-aligned.
NotesWindow(Window):
    title: "Notes"

    OptionStrip:
        id: options
        target: root
        room: max(0, parent.width - 6)
        width: self.used_width
        height: 1
        anchors:
            right: 3
            bottom: 0
```

Item-itemnya adalah `OptionItem`, yang labelnya berupa callable, jadi item-item itu diberikan dari bagian yang
ditulis tangan, setelah konstruktor: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Dalam Python

<!-- shot: 40x9 -->
```python
from navkit.commands import Command
from navkit.reactive import bind, reactive
from navml.widgets.option_strip import OptionItem, OptionStrip
from navml.widgets.window import Window


class ToggleWrap(Command):
    title = "Wrap lines"


class ToggleHidden(Command):
    title = "Show hidden characters"


class Notes(Window):
    keys = {"ctrl+w": ToggleWrap}

    wrap: bool = reactive(True)
    hidden: bool = reactive(False)

    def checks(self, command):
        if isinstance(command, ToggleWrap):
            return self.wrap
        if isinstance(command, ToggleHidden):
            return self.hidden
        return super().checks(command)

    async def on_toggle_wrap(self, command) -> bool:
        self.wrap = not self.wrap
        return True

    async def on_toggle_hidden(self, command) -> bool:
        self.hidden = not self.hidden
        return True


def example() -> Notes:
    notes = Notes(title="Notes", x=2, y=1, width=36, height=7)
    strip = OptionStrip(parent=notes)
    strip.target = notes
    strip.items = (
        OptionItem(ToggleWrap, lambda: "Wrap", tooltip=lambda: "Wrap long lines"),
        OptionItem(ToggleHidden, lambda: "Hidden", tooltip=lambda: "Show tabs and line ends"),
    )
    strip.room = bind(lambda s: max(0, s.parent.width - 6))
    strip.width = bind(lambda s: s.used_width)
    strip.height = 1
    strip.x = bind(lambda s: s.parent.width - s.width - 3)
    strip.y = bind(lambda s: s.parent.height - 1)
    return notes
```

Strip ini hanya menggambar item-itemnya, tidak ada apa pun di antaranya, sehingga di atas bingkai, garis bingkai itu
sendiri tetap terlihat. Strip ini mengambil warna dari wadah tempatnya berada; stylesheet pustaka tidak memiliki aturan
yang membedakan item yang menyala dari yang lain, jadi berikan aturan itu di tempat strip itu berada:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (tombol milik jendela) dan klik pada `[Wrap]` menjalankan perintah yang sama, dan strip menyala dari jawaban
yang sama; tidak ada yang perlu memberitahunya.

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `items` | `()` | `OptionItem`-nya, dari kiri ke kanan. Diganti, tidak pernah diubah di tempat. |
| `target` | `None` | Milik siapa opsi-opsi itu: widget tempat perintah sebuah klik dimulai, dan yang `checks` serta `enables`-nya menjawab. |
| `room` | `0` | Jumlah kolom yang tersedia; item yang akan melewatinya ditinggalkan, yang terakhir lebih dulu. |
| `used_width` | terhitung | Lebar yang diambil item-item yang ditampilkan, untuk diikatkan ke `width`. |

Sebuah `OptionItem(command, label, lit=None, tooltip=None)`:

| Bidang | Artinya |
|---|---|
| `command` | Perintah yang dijalankan sebuah klik, berupa kelas atau instans. |
| `label` | Callable yang memberikan teks di antara kurung siku; `""` meninggalkan item itu untuk sementara. |
| `lit` | Callable yang menimpa `checks` perintah itu: menyala untuk suatu nilai, bukan untuk sakelar. |
| `tooltip` | Callable yang memberikan apa item itu; tombol yang terikat pada perintahnya ditambahkan sesudahnya. |

`option_label(word, (unicode, nerd), glyphs)` memilih simbol yang dapat digambar oleh tingkat glyph terminal, jika
tidak, kata itu. Bagian `::item` menerima keadaan `:checked` (aktif) dan `:disabled` (perintahnya tidak dapat
dijalankan).

## Lihat juga

- [`OptionStrip` di referensi pustaka](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), yang bingkainya biasanya menjadi tempat strip ini
- [Peristiwa, perintah dan tombol](../05-events-commands-keys.md) untuk `checks` dan `enables`
