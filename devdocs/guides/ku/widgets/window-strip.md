<!-- source: f217fd9d443a -->
# WindowStrip

Paceyên [Desktop](desktop.md)-ekê li ser rêzekê, bi jimareyê, ya herî jor nîşankirî; tikandinek li ser yekê wê tîne
pêş û teker di nav wan de gav bi gav diçe. Navigator wê li dawiya rastê ya barika xwe ya menuyê datîne. Heta ku kêmtir
ji du pace hebin ew tiştekî xêz nake, çimkî yek qet ji ber çavan wenda nabe.

![Barikeke menuyê bi rêza paceyan li dawiya wê ya rastê, li ser sê paceyan](../../en/widgets/shots/window-strip.svg)

## Di nîşankirinê de

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

Rêz piştî barikê tê da ku li ser wê xêz bike.

## Di Python-ê de

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `desktop` | `None` | Sermaseya ku paceyên wê têne lîstekirin. |
| `labels` | `False` | Gelo çîpek piştî jimara xwe `short_name()`-a paceyê hildigire. |
| `align` | `"left"` | Çîp li kîjan dawiya firehiya wê dimînin: `"left"` an `"right"`. |

Navên ku ji bo firehiyê pir dirêj in wekhev têne kurt kirin, heta tenê jimaran; tiştê ku dîsa jî cih nagire li
dawiyê wek `+3` tê jimartin. Şîreta çîpekê navê paceya wê yê tevahî û bişkojka ku wê tîne pêş e.

Beşên wê ji bo pelê şêwazan: `WindowStrip::chip` û `WindowStrip::number`, her yek bi `:selected` ji bo paceya herî
jor.

## Bûyer û bişkojk

Ew tu bişkojkê nagire. Tikandinek li ser çîpekê wê paceyê çalak dike; teker li ser rêzê jimara din an ya berê tîne
pêş, ji ya dawî vedigere ya yekem.

## Binêre jî

- [`WindowStrip` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Pace û menu](../10-windows-and-menus.md)
