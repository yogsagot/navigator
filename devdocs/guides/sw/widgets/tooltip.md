<!-- source: 9c2100ae9b4a -->
# Tooltip

Kisanduku ambacho `tooltip` ya wijeti huonyeshwa ndani yake: navkit huweka kimoja kando ya kielekezi cha kipanya wakati kipanya kimetulia juu ya wijeti yenye kidokezo, na hukiondoa kwenye ingizo linalofuata. Shift+F11 huonyesha kidokezo cha mahali kibodi ilipo, kwa terminali isiyoripoti kielekezi kilichotulia na kwa yeyote asiyetumia kipanya. Wewe unatoa maandishi; programu hutengeneza kisanduku.

![Kisanduku cha mazungumzo ambacho kisanduku chake cha pili cha kuteua kinalengwa, kidokezo chake kikionyeshwa chini yake](../../en/widgets/shots/tooltip.svg)

## Katika markup

`tooltip` ni sifa ya kila wijeti, kwa hiyo ni mstari mmoja popote wijeti inapotangazwa:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Kikundi (cluster) hupokea kidokezo kimoja kwa kila kipengee (`tooltips`); kipengee kisicho nacho huonyesha `tooltip` ya kikundi chenyewe. Wijeti isiyo na kidokezo huonyesha kile ambacho babu wa karibu zaidi mwenye kimoja anasema.

## Katika Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Picha ni Shift+F11 ikibonyezwa kwenye kisanduku cha pili cha kuteua: `app.show_focus_tooltip()` hufanya vivyo hivyo kutoka kwenye msimbo. Wijeti inayochora vitu kadhaa hujibu kulingana na mahali, kwa kubatilisha `tooltip_at(x, y)`, na husema kibodi iko wapi kati yake kwa `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Vitufe katika kidokezo

Mfuatano wa kawaida (string) huonyeshwa kama ulivyo, pamoja na tildi zote, kwa hiyo njia ya faili kamwe haihitaji kuepushwa (escaping). Ili kutenganisha kitufe kwa rangi ya `key` ya kidokezo, jenga maandishi kwa `with_keys`, ambayo huyafanya kuwa `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Sifa

| Kwenye wijeti yoyote | Ni nini |
|---|---|
| `tooltip` | Kile ambacho kipanya kikitulia juu yake huonyesha; `""` kwa hakuna. |
| `tooltip_passes` | Kama, ikiwa haina yake yenyewe, huwaruhusu mababu zake kujibu. `False` kwenye upau wa kusogeza wa orodha. |
| `tooltip_at(x, y)` | Kidokezo katika nukta kwenye viwianishi vyake yenyewe: `tooltip`, isipokuwa ikibatilishwa. |
| `tooltip_anchor()` | Mahali kibodi ilipo ndani yake, kwa Shift+F11: kishale cha kuandika, la sivyo pembe. |

| Kwenye programu | Ni nini |
|---|---|
| `tooltip_delay` | Milisekunde ambazo kielekezi hutulia kabla kisanduku hakijaonyeshwa. |
| `show_focus_tooltip()` | Huonyesha kidokezo cha kibodi sasa hivi; `False` pasipo nacho. |

Wijeti ya `Tooltip` yenyewe ina `text` (mstari mmoja kwa kila `\n`) na `anchor`, seli ya kielekezi. Hujiweka seli moja chini na kulia ya anchor, au kushoto yake au juu yake pale ambapo ingepita ukingo, na hukunja mistari iliyo mipana kuliko skrini. Sehemu yake ya `::key` hupaka rangi vitufe vilivyotajwa katika `Markup`.

## Tazama pia

- [`Tooltip` katika marejeo ya maktaba](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), kisanduku kinachoondoka chenyewe
- [Widget](widget.md), ambapo `tooltip` imetangazwa
