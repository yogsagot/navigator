<!-- source: 0c7682ce2495 -->
# OptionStrip

Oyna parametrlari qatori, har biri qavs ichidagi qisqa yorliq; u yoqilganda yonib turadi va bosish bilan
almashtiriladi, xuddi muharrir va koʻruvchining pastki ramkasidagilar kabi: `═[↩]═[¶]═`. Har bir band -- buyruq: uning
yonib turishi buyruqning `checks` javobi, kulrang boʻlishi esa uning `enables` javobi, shuning uchun tasma va
menyular hech qachon bir-biriga zid boʻla olmaydi.

![Pastki ramkasida parametrlar tasmasi bor oyna, Wrap yonib turibdi, Hidden esa yoʻq](../../en/widgets/shots/option-strip.svg)

## Belgilashda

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

Bandlar -- `OptionItem` lar, ularning yorliqlari chaqiriladigan obyektlar (callable), shuning uchun ular qoʻlda
yozilgan yarmidan, konstruktordan keyin beriladi: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Python da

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

Tasma faqat oʻz bandlarini chizadi, ular orasidagi hech narsani chizmaydi, shuning uchun ramka ustida ramkaning oʻz
chizigʻi koʻrinib turadi. U ichida turgan narsaning ranglarini oladi; kutubxonaning uslublar jadvalida yonib turgan
bandni qolganlaridan ajratadigan qoida yoʻq, shuning uchun u turgan joyda unga shunday qoidani bering:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (oynaning tugmasi) va `[Wrap]` ni bosish bir xil buyruqni bajaradi, tasma esa xuddi shu javobdan yonadi; unga
hech narsa aytish shart emas.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `items` | `()` | `OptionItem` lar, chapdan oʻngga. Almashtiriladi, hech qachon joyida oʻzgartirilmaydi. |
| `target` | `None` | Parametrlar kimniki: bosish buyrugʻi boshlanadigan vidjet, uning `checks` va `enables` i javob beradi. |
| `room` | `0` | Mavjud ustunlar; undan oshib ketadigan bandlar tashlab ketiladi, oxirgisidan boshlab. |
| `used_width` | hisoblanadigan | Koʻrsatilgan bandlar egallaydigan joy, `width` ni unga bogʻlash uchun. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Maydon | Nima u |
|---|---|
| `command` | Bosish bajaradigan buyruq, sinf yoki nusxa. |
| `label` | Qavslar orasidagi matnni beradigan chaqiriladigan obyekt; `""` bandni hozircha tashlab ketadi. |
| `lit` | Buyruqning `checks` ini almashtiradigan chaqiriladigan obyekt: kalit uchun emas, qiymat uchun yonadi. |
| `tooltip` | Band nima ekanini beradigan chaqiriladigan obyekt; uning buyrugʻiga biriktirilgan tugma undan keyin qoʻshiladi. |

`option_label(word, (unicode, nerd), glyphs)` terminalning glif darajasi chiza oladigan belgini, aks holda soʻzni
tanlaydi. `::item` qismi `:checked` (yoqilgan) va `:disabled` (uning buyrugʻini bajarib boʻlmaydi) holatlarini oladi.

## Shuningdek qarang

- [`OptionStrip` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), u odatda uning ramkasida turadi
- `checks` va `enables` uchun [Hodisalar, buyruqlar va tugmalar](../05-events-commands-keys.md)
