<!-- source: 0c7682ce2495 -->
# OptionStrip

Bir pencerenin seçeneklerinden oluşan bir satır; her biri köşeli parantez içinde kısa bir etiket, açıkken yanar ve
bir tıklamayla değiştirilir, tıpkı düzenleyicinin ve görüntüleyicinin alt çerçevesindekiler gibi: `═[↩]═[¶]═`. Her
öğe bir komuttur: yanıp yanmadığı komutun `checks` yanıtı, grileşip grileşmediği `enables` yanıtıdır; böylece şerit
ile menüler asla birbiriyle çelişemez.

![Alt çerçevesinde bir seçenek şeridi olan bir pencere, Wrap yanıyor, Hidden yanmıyor](../../en/widgets/shots/option-strip.svg)

## İşaretleme dilinde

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

Öğeler, etiketleri çağrılabilir nesneler olan `OptionItem`'lardır; bu yüzden elle yazılmış yarıdan, kurucudan sonra
verilirler: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Python'da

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

Şerit yalnızca öğelerini çizer, aralarına hiçbir şey çizmez; böylece bir çerçevenin üzerinde çerçevenin kendi çizgisi
görünür. İçinde durduğu öğenin renklerini alır; kütüphanenin stil sayfasında yanan bir öğeyi diğerlerinden ayıran
bir kural yoktur, bu yüzden durduğu yerde ona bir kural verin:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (pencerenin tuşu) ve `[Wrap]` üzerine bir tıklama aynı komutu çalıştırır ve şerit aynı yanıta göre yanar;
ona hiçbir şeyin söylemesi gerekmez.

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `items` | `()` | Soldan sağa `OptionItem`'lar. Değiştirilir, asla yerinde değiştirilmez. |
| `target` | `None` | Seçeneklerin kime ait olduğu: bir tıklamanın komutunun başladığı ve `checks` ile `enables` yanıtlarını veren widget. |
| `room` | `0` | Var olan sütunlar; bunu aşacak öğeler, sondan başlayarak dışarıda bırakılır. |
| `used_width` | hesaplanan | Gösterilen öğelerin kapladığı, `width` değerinin bağlanması için. |

Bir `OptionItem(command, label, lit=None, tooltip=None)`:

| Alan | Nedir |
|---|---|
| `command` | Bir tıklamanın çalıştırdığı komut, bir sınıf ya da bir örnek. |
| `label` | Köşeli parantezlerin arasındaki metni veren bir çağrılabilir; `""` öğeyi şimdilik dışarıda bırakır. |
| `lit` | Komutun `checks` yanıtını geçersiz kılan bir çağrılabilir: bir anahtar için değil, bir değer için yanmak. |
| `tooltip` | Öğenin ne olduğunu veren bir çağrılabilir; komutuna atanmış tuş arkasına eklenir. |

`option_label(word, (unicode, nerd), glyphs)`, terminalin glif düzeyinin çizebileceği bir simge seçer, yoksa sözcüğü.
`::item` parçası `:checked` (açık) ve `:disabled` (komutu çalışamaz) durumlarını alır.

## Ayrıca bakınız

- [`OptionStrip`, kütüphane başvurusunda](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- Genellikle çerçevesinde durduğu [Window](window.md)
- `checks` ve `enables` için [Olaylar, komutlar ve tuşlar](../05-events-commands-keys.md)
