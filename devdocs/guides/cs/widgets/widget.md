<!-- source: c7cb46934b2d -->
# Widget

Základní třída navkitu, kterou je všechno na obrazovce: obdélník v rodiči, s potomky, se stylem ze šablony stylů a s
metodou `render`, která ho vykreslí. Vlastní widget je podtřída, která svůj stav deklaruje jako pole `reactive` a
vykresluje je; cokoli, co některé z nich změní, ho překreslí.

![Tři ukazatele úrovně kreslené vlastním widgetem: CPU, Memory a Disk](../../en/widgets/shots/widget.svg)

## Ve značkování

Dokument, jehož kořen nemá základ, `Name:`, je odvozen od `Widget`. Značkování sestavuje widget z jiných; ten, který
se vykresluje sám, to dělá v metodě `render` své ručně psané poloviny.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## V Pythonu

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

Obyčejná podtřída `Widget` přijímá jen klíčové argumenty základní třídy (geometrii, `parent`, `inline_style`): její
vlastní reaktivní pole se přiřazují až po vytvoření. Komponenta ze značkování a [Control](control.md) přijímají i
ty své jako klíčové argumenty. Obyčejný `Widget` rozmístí své potomky do vlastní velikosti, pokud některá strana
není navázaná: `pin_rect` naváže všechny čtyři.

Šablona stylů stylizuje novou třídu podle jejího jména a její části za `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Text se vykresluje pomocí `draw_text` nebo `draw_runs`, nikdy po jednotlivých buňkách, aby hebrejština a arabština
vyšly ve správném pořadí.

## Co podtřída používá

| Jméno | Co to je |
|---|---|
| `x`, `y`, `width`, `height` | Jeho místo v rodiči. Navažte je (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), aby se udržely. |
| `visible` | Zda se on a jeho potomci vykreslují a jsou dosažitelní. |
| `can_focus` | Zda přebírá klávesnici; `focus()` mu ji předá. |
| `tooltip` | Co ukáže myš, která na něm spočine; `tooltip_at(x, y)` pro widget, který vykresluje několik věcí. |
| `inline_style`, `merge_style()` | Jeho vlastní deklarace, nad deklaracemi šablony. `style` se počítá z obou. |
| `parts`, `part_style(name, **states)` | Kusy, které vykresluje vlastním vzhledem, a jak každý vypadá v daném stavu. |
| `default_height` | Jeho výška, není-li žádná zadána. |
| `render(surface)` | Vykreslí ho, v jeho vlastních souřadnicích. |
| `mounted()`, `unmounting()` | Když se připojí k živému stromu a když ho opouští: zde se spouštějí a zastavují efekty a časovače. |
| `on_key`, `on_mouse_click`, `on_<event>` | Obsluhy, všechny `async`; `True` znamená obslouženo. |
| `keys` | Tabulka kláves, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Jeho potomci. |
| `emit(event)` | Vyšle událost k němu a jeho předkům. |

## Viz také

- [`Widget` v referenční příručce knihovny](../../../reference/navkit/widget.md#widget)
- [Control](control.md), základ všeho, co v dialogovém okně může mít fokus
- [Widgety z Pythonu](../11-widgets-from-python.md) a [Šablony stylů](../06-stylesheets.md)
