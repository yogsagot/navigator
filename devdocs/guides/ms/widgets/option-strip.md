<!-- source: 0c7682ce2495 -->
# OptionStrip

Sebaris pilihan sebuah tetingkap, setiap satu label pendek dalam kurungan, menyala selagi ia hidup dan ditukar dengan
klik, seperti pilihan editor dan pemapar pada bingkai bawahnya: `═[↩]═[¶]═`. Setiap item ialah satu arahan: sama ada
ia menyala ialah jawapan `checks` arahan itu, sama ada ia dikelabukan ialah jawapan `enables` miliknya, jadi jalur ini dan
menu-menu tidak akan pernah bercanggah.

![Tetingkap dengan jalur pilihan pada bingkai bawahnya, Wrap menyala dan Hidden tidak](../../en/widgets/shots/option-strip.svg)

## Dalam penanda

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

Item-itemnya ialah `OptionItem`, yang labelnya boleh dipanggil (callable), jadi ia diberikan dari separuh tulisan
tangan, selepas pembina: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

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

Jalur itu hanya melukis item-itemnya, tiada apa-apa di antaranya, jadi pada sebuah bingkai garisan bingkai itu sendiri
kelihatan menembusinya. Ia mengambil warna apa yang didudukinya; helaian gaya pustaka tidak mempunyai peraturan yang
membezakan item yang menyala daripada yang lain, jadi berikan satu peraturan di tempat ia berada:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (kekunci tetingkap itu) dan klik pada `[Wrap]` menjalankan arahan yang sama, dan jalur itu menyala daripada
jawapan yang sama; tiada apa yang perlu memberitahunya.

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `items` | `()` | `OptionItem`, dari kiri ke kanan. Digantikan, tidak pernah diubah di tempatnya. |
| `target` | `None` | Pilihan siapa: widget tempat arahan klik bermula, dan yang `checks` dan `enables` miliknya menjawab. |
| `room` | `0` | Bilangan lajur yang ada; item yang akan melepasinya ditinggalkan, yang terakhir dahulu. |
| `used_width` | dikira | Ruang yang diambil oleh item yang dipaparkan, untuk diikat kepada `width`. |

Sebuah `OptionItem(command, label, lit=None, tooltip=None)`:

| Medan | Maksudnya |
|---|---|
| `command` | Arahan yang dijalankan oleh klik, sebuah kelas atau tika. |
| `label` | Callable yang memberi teks di antara kurungan; `""` meninggalkan item itu buat masa ini. |
| `lit` | Callable yang mengatasi `checks` arahan itu: menyala untuk suatu nilai dan bukannya suis. |
| `tooltip` | Callable yang memberi apa item itu; kekunci yang diikat kepada arahannya ditambah selepasnya. |

`option_label(word, (unicode, nerd), glyphs)` memilih simbol yang boleh dilukis oleh tahap glif terminal, jika tidak
perkataan itu. Bahagian `::item` menerima keadaan `:checked` (hidup) dan `:disabled` (arahannya tidak boleh
dijalankan).

## Lihat juga

- [`OptionStrip` dalam rujukan pustaka](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), yang bingkainya biasanya menjadi tempat ia berada
- [Peristiwa, arahan dan kekunci](../05-events-commands-keys.md) untuk `checks` dan `enables`
