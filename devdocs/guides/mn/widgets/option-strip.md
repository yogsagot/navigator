<!-- source: 0c7682ce2495 -->
# OptionStrip

Цонхны сонголтуудын эгнээ: тус бүр нь дөрвөлжин хаалтан доторх богино шошго, асаалттай үедээ гэрэлтэж, дарахад сэлгэгддэг; засварлагч ба харагчийн доод хүрээн дээр байдагтай адил: `═[↩]═[¶]═`. Зүйл бүр нэг тушаал: гэрэлтэх эсэх нь тушаалын `checks` хариу, саарал болох эсэх нь түүний `enables` хариу тул зурвас ба цэсүүд хэзээ ч зөрөхгүй.

![Доод хүрээн дээрээ сонголтын зурвастай цонх, Wrap гэрэлтэж, Hidden гэрэлтээгүй](../../en/widgets/shots/option-strip.svg)

## Тэмдэглэгээнд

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

Зүйлүүд нь `OptionItem`-ууд бөгөөд тэдгээрийн шошго нь дуудаж болох объект (callable) тул гараар бичсэн хагасаас, байгуулагчийн дараа өгнө: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Python-д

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

Зурвас зөвхөн зүйлүүдээ зурдаг, тэдгээрийн хооронд юу ч зурдаггүй тул хүрээн дээр хүрээний өөрийн шугам харагдана. Энэ нь байрласан газрынхаа өнгийг авдаг; сангийн загварын хүснэгтэд гэрэлтсэн зүйлийг бусдаас ялгах дүрэм байхгүй тул байрласан газарт нь нэгийг өгнө үү:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (цонхны товч) ба `[Wrap]` дээр дарах нь ижил тушаалыг ажиллуулж, зурвас ижил хариунаас гэрэлтэнэ; түүнд юу ч хэлэх шаардлагагүй.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `items` | `()` | Зүүнээс баруун тийш `OptionItem`-ууд. Сольдог, хэзээ ч байранд нь өөрчилдөггүй. |
| `target` | `None` | Хэний сонголтууд вэ: дарсны тушаал эхэлдэг, `checks` ба `enables` нь хариулдаг виджет. |
| `room` | `0` | Байгаа баганууд; түүнээс давах зүйлүүд хасагдана, сүүлийнх нь хамгийн түрүүнд. |
| `used_width` | тооцоолсон | Харагдах зүйлүүдийн эзлэх өргөн, `width`-ийг үүнд холбохын тулд. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Талбар | Юу вэ |
|---|---|
| `command` | Дарахад ажиллах тушаал, класс эсвэл объект. |
| `label` | Хаалтан доторх текстийг өгдөг callable; `""` бол зүйлийг одоохондоо хасна. |
| `lit` | Тушаалын `checks`-ийг дарах callable: сэлгүүр биш, утгын хувьд гэрэлтэнэ. |
| `tooltip` | Зүйл юу болохыг өгдөг callable; түүний тушаалд холбосон товч араас нь нэмэгдэнэ. |

`option_label(word, (unicode, nerd), glyphs)` нь терминалын глифийн түвшний зурж чадах тэмдгийг, эс бөгөөс үгийг сонгоно. `::item` хэсэг `:checked` (асаалттай) ба `:disabled` (тушаал нь ажиллах боломжгүй) төлөвүүдийг авна.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `OptionStrip`](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), ихэвчлэн түүний хүрээн дээр байрладаг
- `checks` ба `enables`-ийн тухай [Үйл явдал, тушаал ба товч](../05-events-commands-keys.md)
