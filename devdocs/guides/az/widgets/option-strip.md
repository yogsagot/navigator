<!-- source: 0c7682ce2495 -->
# OptionStrip

Pəncərənin seçimlərinin sırası; hər biri mötərizədə qısa nişandır, açıq olanda işıqlanır və kliklə dəyişdirilir,
redaktorun və baxışın aşağı çərçivəsindəki kimi: `═[↩]═[¶]═`. Hər bənd bir əmrdir: işıqlanıb-işıqlanmaması əmrin
`checks` cavabı, boz olub-olmaması isə `enables` cavabıdır, beləliklə zolaq və menyular heç vaxt bir-biri ilə
ziddiyyət təşkil edə bilməz.

![Aşağı çərçivəsində seçim zolağı olan pəncərə, Wrap işıqlanıb, Hidden isə yox](../../en/widgets/shots/option-strip.svg)

## Nişanlamada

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

Bəndlər `OptionItem`-lərdir, onların nişanları çağırıla bilən obyektlərdir (callable), ona görə də onlar əl ilə
yazılmış yarıdan, konstruktordan sonra verilir: `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Python-da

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

Zolaq yalnız öz bəndlərini çəkir, onların arasında heç nə çəkmir, ona görə də çərçivənin üzərində çərçivənin öz xətti
görünür. O, içində durduğu şeyin rənglərini götürür; kitabxananın üslub cədvəlində işıqlanmış bəndi qalanlardan
ayıran qayda yoxdur, ona görə də onu durduğu yerdə verin:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (pəncərənin düyməsi) və `[Wrap]` üzərində klik eyni əmri işə salır, zolaq da eyni cavabdan işıqlanır; ona
heç nə demək lazım deyil.

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `items` | `()` | `OptionItem`-lər, soldan sağa. Əvəz olunur, heç vaxt yerində dəyişdirilmir. |
| `target` | `None` | Seçimlərin kimə aid olduğu: klikin əmrinin başladığı və `checks` və `enables`-i cavab verən vidcet. |
| `room` | `0` | Mövcud sütunlar; ondan kənara çıxacaq bəndlər buraxılır, sonuncudan başlayaraq. |
| `used_width` | hesablanır | Göstərilən bəndlərin tutduğu yer, `width`-i ona bağlamaq üçün. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Sahə | Nədir |
|---|---|
| `command` | Klikin işə saldığı əmr, sinif və ya nümunə. |
| `label` | Mötərizələr arasındakı mətni verən callable; `""` bəndi hələlik buraxır. |
| `lit` | Əmrin `checks`-ini əvəz edən callable: açar deyil, qiymət üçün işıqlanma. |
| `tooltip` | Bəndin nə olduğunu verən callable; onun əmrinə təyin olunmuş düymə ondan sonra əlavə olunur. |

`option_label(word, (unicode, nerd), glyphs)` terminalın qlif səviyyəsinin çəkə bildiyi simvolu, əks halda sözü
seçir. `::item` hissəsi `:checked` (açıq) və `:disabled` (əmri işləyə bilmir) vəziyyətlərini qəbul edir.

## Həmçinin baxın

- [`OptionStrip` kitabxana arayışında](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), adətən onun çərçivəsində durur
- `checks` və `enables` üçün [Hadisələr, əmrlər və düymələr](../05-events-commands-keys.md)
