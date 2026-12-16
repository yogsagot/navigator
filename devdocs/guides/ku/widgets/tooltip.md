<!-- source: 9c2100ae9b4a -->
# Tooltip

Qutiya ku `tooltip`-a widgetekê tê de tê nîşandan: dema mişk li ser widgeteke ku yek heye disekine, navkit yekê li
kêleka nîşankera mişkê derdixe, û bi têketina din re wê radike. Shift+F11 şîreta cihê ku klavye lê ye nîşan dide, ji
bo termînaleke ku sekinîna nîşankerê ragihîne nake û ji bo kesê ku destê xwe nadirêjîne mişkê. Tu nivîsê didî;
sepan qutiyê çêdike.

![Diyalogek ku qutiya wê ya nîşankirinê ya duyem di fokusê de ye, şîreta wê li bin wê tê nîşandan](../../en/widgets/shots/tooltip.svg)

## Di nîşankirinê de

`tooltip` taybetmendiyeke her widgetê ye, ji ber vê yekê li ku derê widget were danasîn yek rêz e:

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

Cluster-ek ji her hêmanê re şîretekê digire (`tooltips`); hêmaneke bê şîret `tooltip`-a cluster-ê bi xwe nîşan dide.
Widgeteke bê şîret tiştê ku bav û kalê herî nêzîk ê ku yek heye dibêje nîşan dide.

## Di Python-ê de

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

Wêne Shift+F11 e ku li ser qutiya nîşankirinê ya duyem hatiye pêlêkirin: `app.show_focus_tooltip()` heman tiştî ji
kodê dike. Widgeteke ku çend tiştan xêz dike li gorî cihê bersiv dide, bi ji nû ve nivîsandina `tooltip_at(x, y)`, û
bi `tooltip_anchor()` dibêje klavye di nav wan de li ku ye:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Bişkojk di şîretekê de

Rêzikeke sade wek xwe tê nîşandan, bi tîldeyan û hemûyan, ji ber vê yekê rêçek qet ne hewceyî escape-ê ye. Ji bo ku
bişkojkekê bi rengê `key` yê şîretê cuda bikî, nivîsê bi `with_keys` ava bike, ku wê dike `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Taybetmendî

| Li ser her widgetê | Çi ye |
|---|---|
| `tooltip` | Tiştê ku mişkê li ser wê sekinî nîşan dide; `""` ji bo tunebûnê. |
| `tooltip_passes` | Gelo, dema ya wê ya xwe tune be, dihêle bav û kalên wê bersiv bidin. Li ser barika gerandinê ya lîsteyekê `False`. |
| `tooltip_at(x, y)` | Şîreta li xaleke di koordînatên wê bi xwe de: `tooltip`, heke ji nû ve nehatibe nivîsandin. |
| `tooltip_anchor()` | Klavye di wê de li ku ye, ji bo Shift+F11: caret, an na goşe. |

| Li ser sepanê | Çi ye |
|---|---|
| `tooltip_delay` | Mîlîçirkeyên ku nîşankera mişkê disekine berî ku qutî xuya bibe. |
| `show_focus_tooltip()` | Şîreta klavyeyê niha nîşan dide; li cihê ku tune be `False`. |

Widgeta `Tooltip` bi xwe `text` (bi `\n` rêzek) û `anchor`, şaneya nîşankerê, heye. Ew xwe şaneyek li jêr û li rastê
anchor-ê datîne, an li çepê an li jorê wê li cihê ku dê ji qeraxê derbas bibe, û rêzên ji ekranê firehtir dipeçe.
Beşa wê ya `::key` bişkojkên ku di `Markup`-ê de hatine binavkirin reng dike.

## Binêre jî

- [`Tooltip` di referansa pirtûkxaneyê de](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), qutiyek ku bi xwe diçe
- [Widget](widget.md), cihê ku `tooltip` tê danasîn
