<!-- source: 9c2100ae9b4a -->
# Tooltip

Տուփը, որում ցուցադրվում է վիջեթի `tooltip`-ը․ navkit-ը այն դնում է ցուցիչի կողքին, երբ մկնիկը կանգ է առել հուշում (tooltip) ունեցող վիջեթի վրա, և հեռացնում է հաջորդ մուտքի ժամանակ։ Shift+F11-ը ցույց է տալիս այն տեղի հուշումը, որտեղ ստեղնաշարն է՝ այն տերմինալի համար, որը կանգնած ցուցիչի մասին չի հաղորդում, և նրա համար, ով մկնիկին ձեռք չի տալիս։ Դուք տալիս եք տեքստը, տուփը ստեղծում է հավելվածը։

![Երկխոսության պատուհան, որի երկրորդ նշատուփը ֆոկուսում է, և նրա հուշումը ցուցադրված է ներքևում](../../en/widgets/shots/tooltip.svg)

## Նշագրման մեջ

`tooltip`-ը յուրաքանչյուր վիջեթի հատկություն է, ուստի այն մեկ տող է, որտեղ էլ վիջեթը հայտարարված լինի․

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

Կլաստերը յուրաքանչյուր տարրի համար մեկ հուշում է ընդունում (`tooltips`)․ առանց հուշման տարրը ցույց է տալիս կլաստերի սեփական `tooltip`-ը։ Առանց հուշման վիջեթը ցույց է տալիս այն, ինչ ասում է հուշում ունեցող մոտակա նախնին։

## Python-ում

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

Նկարում Shift+F11-ը սեղմված է երկրորդ նշատուփի վրա․ `app.show_focus_tooltip()`-ը նույնն անում է կոդից։ Վիջեթը, որը մի քանի բան է նկարում, պատասխանում է ըստ տեղի՝ վերասահմանելով `tooltip_at(x, y)`-ը, և `tooltip_anchor()`-ով ասում է, թե դրանց մեջ որտեղ է ստեղնաշարը․

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Ստեղներ հուշման մեջ

Պարզ տողը ցուցադրվում է այնպես, ինչպես կա, ալիքանշաններով (tilde) հանդերձ, այնպես որ ճանապարհը երբեք էսկեյփ անելու կարիք չունի։ Ստեղնը հուշման `key` գույնով առանձնացնելու համար տեքստը կառուցեք `with_keys`-ով, որն այն դարձնում է `Markup`․

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Հատկություններ

| Ցանկացած վիջեթում | Ինչ է այն |
|---|---|
| `tooltip` | Ինչ է ցույց տալիս նրա վրա կանգնած մկնիկը․ `""`՝ ոչինչ։ |
| `tooltip_passes` | Արդյոք, սեփականը չունենալու դեպքում, թույլ է տալիս, որ պատասխանեն նրա նախնիները։ Ցուցակի ոլորման գոտու վրա՝ `False`։ |
| `tooltip_at(x, y)` | Հուշումը իր սեփական կոորդինատներում տրված կետում՝ `tooltip`, եթե վերասահմանված չէ։ |
| `tooltip_anchor()` | Որտեղ է ստեղնաշարը դրա մեջ, Shift+F11-ի համար՝ տեքստային կուրսորը, այլապես՝ անկյունը։ |

| Հավելվածում | Ինչ է այն |
|---|---|
| `tooltip_delay` | Միլիվայրկյաններ, որոնց ընթացքում ցուցիչը պետք է կանգնած մնա, նախքան տուփը կհայտնվի։ |
| `show_focus_tooltip()` | Հիմա ցույց է տալիս ստեղնաշարի տեղի հուշումը․ `False`, որտեղ այն չկա։ |

`Tooltip` վիջեթն ինքն ունի `text` (տողերը՝ `\n`-ով բաժանված) և `anchor`՝ ցուցիչի բջիջը։ Այն իրեն տեղադրում է խարիսխից մեկ բջիջ ներքև և աջ, կամ ձախ կամ վերև, որտեղ այլապես կանցներ եզրից, և տողադարձում է էկրանից լայն տողերը։ Նրա `::key` մասը գունավորում է `Markup`-ում նշված ստեղները։

## Տե՛ս նաև

- [`Tooltip` գրադարանի տեղեկատուում](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md)՝ տուփ, որն ինքն իրեն անհետանում է
- [Widget](widget.md), որտեղ հայտարարված է `tooltip`-ը
