<!-- source: 9c2100ae9b4a -->
# Tooltip

Rámeček, ve kterém se zobrazuje `tooltip` widgetu: navkit ho vedle ukazatele zobrazí, když myš spočine na widgetu,
který tip (tooltip) má, a při dalším vstupu ho skryje. Shift+F11 ukáže tip místa, kde je klávesnice, pro terminál,
který spočinutí ukazatele nehlásí, a pro každého, kdo po myši nesahá. Vy dodáte text; rámeček vytvoří aplikace.

![Dialogové okno s fokusem na druhém zaškrtávacím poli a jeho tipem zobrazeným pod ním](../../en/widgets/shots/tooltip.svg)

## Ve značkování

`tooltip` je vlastnost každého widgetu, takže je to jeden řádek, ať je widget deklarován kdekoli:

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

Skupina (cluster) bere jeden tip na položku (`tooltips`); položka bez něj ukáže vlastní `tooltip` skupiny. Widget bez
tipu ukáže to, co říká nejbližší předek, který tip má.

## V Pythonu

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

Obrázek ukazuje Shift+F11 stisknuté na druhém zaškrtávacím poli: `app.show_focus_tooltip()` udělá totéž z kódu.
Widget, který vykresluje několik věcí, odpovídá podle místa tak, že přepíše `tooltip_at(x, y)`, a pomocí
`tooltip_anchor()` říká, kde mezi nimi je klávesnice:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Klávesy v tipu

Obyčejný řetězec se zobrazí tak, jak je, i s vlnovkami, takže cestu nikdy není třeba escapovat. Chcete-li klávesu
odlišit barvou `key` tipu, sestavte text pomocí `with_keys`, které z něj udělá `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Vlastnosti

| Na každém widgetu | Co to je |
|---|---|
| `tooltip` | Co ukáže myš, která na něm spočine; `""` pro žádný tip. |
| `tooltip_passes` | Zda, nemá-li vlastní tip, nechá odpovědět své předky. `False` u posuvníku seznamu. |
| `tooltip_at(x, y)` | Tip v bodě jeho vlastních souřadnic: `tooltip`, není-li přepsáno. |
| `tooltip_anchor()` | Kde v něm je klávesnice, pro Shift+F11: textový kurzor, jinak roh. |

| Na aplikaci | Co to je |
|---|---|
| `tooltip_delay` | Milisekundy, po které ukazatel musí spočinout, než se rámeček zobrazí. |
| `show_focus_tooltip()` | Hned zobrazí tip místa klávesnice; `False` tam, kde žádný není. |

Samotný widget `Tooltip` má `text` (řádek na `\n`) a `anchor`, buňku ukazatele. Umístí se o buňku níže a vpravo od
kotvy, nebo vlevo či nad ní tam, kde by přesáhl okraj, a zalomí řádky širší než obrazovka. Jeho část `::key` barví
klávesy pojmenované v `Markup`.

## Viz také

- [`Tooltip` v referenční příručce knihovny](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), rámeček, který zmizí sám
- [Widget](widget.md), kde je `tooltip` deklarován
