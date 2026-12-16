<!-- source: 0c7682ce2495 -->
# OptionStrip

Պատուհանի ընտրանքների շարք. յուրաքանչյուրը կարճ պիտակ է փակագծերում, որը լուսավորված է, քանի դեռ միացված է, և փոխարկվում է սեղմումով, ինչպես խմբագրիչինն ու դիտիչինն են իրենց ներքևի շրջանակի վրա. `═[↩]═[¶]═`։ Յուրաքանչյուր տարր հրաման է. արդյոք այն լուսավորված է, որոշում է հրամանի `checks` պատասխանը, իսկ արդյոք մոխրագույն է՝ նրա `enables`-ը, ուստի գոտին և մենյուները երբեք չեն կարող հակասել իրար։

![Պատուհան՝ ներքևի շրջանակի վրա ընտրանքների գոտով, Wrap-ը լուսավորված է, Hidden-ը՝ ոչ](../../en/widgets/shots/option-strip.svg)

## Նշագրման մեջ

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

Տարրերը `OptionItem`-եր են, որոնց պիտակները կանչելի օբյեկտներ (callable) են, ուստի դրանք տրվում են ձեռքով գրված կեսից՝ կոնստրուկտորից հետո. `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`։

## Python-ում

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

Գոտին նկարում է միայն իր տարրերը, դրանց միջև ոչինչ, ուստի շրջանակի վրա երևում է շրջանակի սեփական գիծը։ Այն վերցնում է այն տարրի գույները, որում գտնվում է. գրադարանի ոճերի աղյուսակը չունի կանոն, որը լուսավորված տարրը տարբերի մնացածից, ուստի այդպիսի կանոն տվեք այնտեղ, որտեղ այն գտնվում է.

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W-ը (պատուհանի ստեղնը) և `[Wrap]`-ի վրա սեղմումը գործարկում են նույն հրամանը, և գոտին լուսավորվում է նույն պատասխանից. ոչինչ պետք չէ նրան ասել։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `items` | `()` | `OptionItem`-երը՝ ձախից աջ։ Փոխարինվում են, երբեք չեն փոխվում տեղում։ |
| `target` | `None` | Ում ընտրանքներն են դրանք. վիջեթը, որից սկսվում է սեղմման հրամանը, և որի `checks`-ն ու `enables`-ը պատասխանում են։ |
| `room` | `0` | Առկա սյունակները. այն տարրերը, որոնք դուրս կգային դրանից, բաց են թողնվում՝ սկսած վերջինից։ |
| `used_width` | հաշվարկվող | Ինչքան են զբաղեցնում ցույց տրված տարրերը, որպեսզի `width`-ը կապվի դրան։ |

`OptionItem(command, label, lit=None, tooltip=None)`.

| Դաշտ | Ինչ է այն |
|---|---|
| `command` | Հրամանը, որը գործարկում է սեղմումը՝ դաս կամ նմուշ։ |
| `label` | Կանչելի օբյեկտ, որը տալիս է փակագծերի միջև տեքստը. `""`-ը տարրը առայժմ բաց է թողնում։ |
| `lit` | Կանչելի օբյեկտ, որը վերասահմանում է հրամանի `checks`-ը. լուսավորված՝ արժեքի համար, ոչ թե փոխանջատիչի։ |
| `tooltip` | Կանչելի օբյեկտ, որը տալիս է, թե ինչ է տարրը. նրա հրամանին կցված ստեղնը ավելացվում է դրանից հետո։ |

`option_label(word, (unicode, nerd), glyphs)`-ը ընտրում է նշան, որը տերմինալի գլիֆերի մակարդակը կարող է նկարել, այլապես՝ բառը։ `::item` մասն ընդունում է `:checked` (միացված) և `:disabled` (նրա հրամանը չի կարող գործարկվել) վիճակները։

## Տե՛ս նաև

- [`OptionStrip` գրադարանի տեղեկատուում](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), որի շրջանակի վրա այն սովորաբար գտնվում է
- [Իրադարձություններ, հրամաններ և ստեղներ](../05-events-commands-keys.md)՝ `checks`-ի և `enables`-ի համար
