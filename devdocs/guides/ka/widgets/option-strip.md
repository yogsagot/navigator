<!-- source: 0c7682ce2495 -->
# OptionStrip

ფანჯრის ოფციების მწკრივი, თითოეული მოკლე ჭდე კვადრატულ ფრჩხილებში, რომელიც ანთებულია, სანამ ჩართულია, და
დაწკაპუნებით გადაირთვება, ისე, როგორც რედაქტორისა და მნახველის ოფციებია მათ ქვედა ჩარჩოზე: `═[↩]═[¶]═`. ყოველი
პუნქტი ბრძანებაა: ანთებულია თუ არა, ბრძანების `checks`-ის პასუხია, ნაცრისფერია თუ არა — მისი `enables`-ისა, ასე
რომ ზოლი და მენიუები ერთმანეთს ვერასოდეს ეწინააღმდეგებიან.

![ფანჯარა ოფციების ზოლით ქვედა ჩარჩოზე, Wrap ანთებულია, Hidden — არა](../../en/widgets/shots/option-strip.svg)

## მარკირებაში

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

პუნქტები `OptionItem`-ებია, რომელთა ჭდეები გამოძახებადი ობიექტებია (callable), ამიტომ ისინი ხელით დაწერილი
ნახევრიდან, კონსტრუქტორის შემდეგ მიეცემა: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Python-ში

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

ზოლი მხოლოდ თავის პუნქტებს ხატავს, მათ შორის არაფერს, ამიტომ ჩარჩოზე მოთავსებისას ჩარჩოს საკუთარი ხაზი მოჩანს. ის
იღებს იმის ფერებს, რაშიც დგას; ბიბლიოთეკის სტილების ცხრილს არ აქვს წესი, რომელიც ანთებულ პუნქტს დანარჩენებისგან
განასხვავებს, ამიტომ მიეცით მას ასეთი წესი იქ, სადაც დგას:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (ფანჯრის ღილაკი) და დაწკაპუნება `[Wrap]`-ზე ერთსა და იმავე ბრძანებას უშვებს, და ზოლი იმავე პასუხით ინთება;
მისთვის არაფრის თქმა არ არის საჭირო.

## თვისებები

| თვისება | ნაგულისხმევი | რა არის |
|---|---|---|
| `items` | `()` | `OptionItem`-ები, მარცხნიდან მარჯვნივ. იცვლება მთლიანად, არასოდეს ადგილზე. |
| `target` | `None` | ვისი ოფციებია: ვიჯეტი, საიდანაც დაწკაპუნების ბრძანება იწყება და რომლის `checks` და `enables` პასუხობს. |
| `room` | `0` | ხელმისაწვდომი სვეტები; პუნქტები, რომლებიც მას გადააჭარბებდნენ, გამოიტოვება, ბოლოდან დაწყებული. |
| `used_width` | გამოთვლადი | რამდენს იკავებს ნაჩვენები პუნქტები, რომ `width` მასზე მიიბას. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| ველი | რა არის |
|---|---|
| `command` | ბრძანება, რომელსაც დაწკაპუნება უშვებს, კლასი ან ეგზემპლარი. |
| `label` | გამოძახებადი, რომელიც ფრჩხილებს შორის ტექსტს იძლევა; `""` პუნქტს ჯერჯერობით გამოტოვებს. |
| `lit` | გამოძახებადი, რომელიც ბრძანების `checks`-ს ფარავს: ანთებულია მნიშვნელობისთვის და არა გადამრთველისთვის. |
| `tooltip` | გამოძახებადი, რომელიც ამბობს, რა არის პუნქტი; მის შემდეგ ემატება მის ბრძანებაზე მინიჭებული ღილაკი. |

`option_label(word, (unicode, nerd), glyphs)` ირჩევს სიმბოლოს, რომლის დახატვაც ტერმინალის გლიფების დონეს
(glyph tier) შეუძლია, სხვა შემთხვევაში — სიტყვას. ნაწილი `::item` იღებს მდგომარეობებს `:checked` (ჩართულია) და
`:disabled` (მისი ბრძანება ვერ გაეშვება).

## იხილეთ აგრეთვე

- [`OptionStrip` ბიბლიოთეკის ცნობარში](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), რომლის ჩარჩოზეც ის ჩვეულებრივ დგას
- [მოვლენები, ბრძანებები და ღილაკები](../05-events-commands-keys.md) — `checks`-ისა და `enables`-ისთვის
