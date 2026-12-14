<!-- source: 0c7682ce2495 -->
# OptionStrip

Safu ya chaguo za dirisha, kila moja lebo fupi ndani ya mabano, inayowaka ikiwa imewashwa na kubadilishwa kwa mbofyo, kama zile za kihariri na kitazamaji zilivyo kwenye fremu yao ya chini: `═[↩]═[¶]═`. Kila kipengee ni amri: kama kinawaka ni jibu la `checks` la amri, kama kimefifia ni la `enables` yake, kwa hiyo utepe na menyu haviwezi kamwe kutofautiana.

![Dirisha lenye utepe wa chaguo kwenye fremu yake ya chini, Wrap ikiwaka na Hidden haiwaki](../../en/widgets/shots/option-strip.svg)

## Katika markup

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

Vipengee ni `OptionItem`, ambazo lebo zake ni vitu vinavyoitika (callables), kwa hiyo hutolewa kutoka nusu iliyoandikwa kwa mkono, baada ya kiunda (constructor): `self.options.items = (OptionItem(ToggleWrap, lambda: "Wrap"), ...)`.

## Katika Python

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

Utepe huchora vipengee vyake tu, hakuna kitu kati yake, kwa hiyo kwenye fremu mstari wa fremu yenyewe huonekana. Huchukua rangi za kile unachokaa ndani yake; laha ya maktaba haina kanuni inayotofautisha kipengee kinachowaka na vingine, kwa hiyo kipe kimoja mahali kinapokaa:

```nss
Notes OptionStrip::item:checked   { reverse: true }
Notes OptionStrip::item:disabled  { dim: true }
```

Ctrl+W (kitufe cha dirisha) na mbofyo kwenye `[Wrap]` huendesha amri ileile, na utepe huwaka kutokana na jibu lilelile; hakuna kinachohitaji kuuambia.

## Sifa

| Sifa | Chaguomsingi | Ni nini |
|---|---|---|
| `items` | `()` | `OptionItem`, kutoka kushoto kwenda kulia. Hubadilishwa kwa nzima, kamwe si ndani yake. |
| `target` | `None` | Chaguo hizo ni za nani: wijeti ambayo amri ya mbofyo huanzia, na ambayo `checks` na `enables` zake hujibu. |
| `room` | `0` | Safuwima zilizopo; vipengee ambavyo vingezipita huachwa nje, cha mwisho kwanza. |
| `used_width` | iliyokokotolewa | Kile ambacho vipengee vinavyoonyeshwa huchukua, ili `width` ifungwe kwake. |

`OptionItem(command, label, lit=None, tooltip=None)`:

| Sehemu | Ni nini |
|---|---|
| `command` | Amri ambayo mbofyo huendesha, darasa au mfano (instance). |
| `label` | Kitu kinachoitika kinachotoa maandishi kati ya mabano; `""` huacha kipengee nje kwa sasa. |
| `lit` | Kitu kinachoitika kinachobatilisha `checks` ya amri: kuwaka kwa thamani badala ya swichi. |
| `tooltip` | Kitu kinachoitika kinachotoa kipengee ni nini; kitufe kilichofungwa kwa amri yake huongezwa baada yake. |

`option_label(word, (unicode, nerd), glyphs)` huchagua alama ambayo kiwango cha glyph cha terminal kinaweza kuchora, la sivyo neno. Sehemu ya `::item` huchukua hali `:checked` (imewashwa) na `:disabled` (amri yake haiwezi kuendeshwa).

## Tazama pia

- [`OptionStrip` katika marejeo ya maktaba](../../../reference/navml/widgets/option_strip/option_strip.md#optionstrip)
- [Window](window.md), ambalo fremu yake kwa kawaida ndipo unapokaa
- [Matukio, amri na vitufe](../05-events-commands-keys.md) kwa `checks` na `enables`
