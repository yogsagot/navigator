<!-- source: c7cb46934b2d -->
# Widget

A navkit alaposztálya, amely minden, ami a képernyőn van: egy téglalap a szülőjében, gyermekekkel, a stíluslapból
származó stílussal, és egy `render` metódussal, amely kirajzolja. Egy saját widget olyan alosztály, amely az
állapotát `reactive` mezőkként deklarálja, és kirajzolja őket; bármi, ami egyet megváltoztat, újrarajzolja.

![Három szintjelző, amelyet egy saját widget rajzol: CPU, Memory és Disk](../../en/widgets/shots/widget.svg)

## A jelölőnyelvben

Az a dokumentum, amelynek gyökere nem kap alaposztályt (`Name:`), a `Widget` osztályból származik. A jelölés
másokból épít fel egy widgetet; az, amelyik magát rajzolja, ezt a kézzel írt felének `render` metódusában teszi.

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

## Pythonban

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

Egy egyszerű `Widget`-alosztály csak az alaposztály kulcsszavait fogadja (geometria, `parent`, `inline_style`): a
saját reaktív mezőit a létrehozása után kapja értékadással. Egy jelölésbeli komponens és egy [Control](control.md) a
sajátjait is kulcsszóként fogadja. Egy egyszerű `Widget` a gyermekeit a saját méretére rendezi, hacsak egy oldaluk
nincs kötve: a `pin_rect` mind a négyet köti.

Egy stíluslap az új osztályt a nevével stílusozza, a részeit pedig a `::` után:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

A szöveg `draw_text` vagy `draw_runs` hívással rajzolódik, soha nem cellánként, így a héber és az arab szöveg
helyes sorrendben jelenik meg.

## Amit egy alosztály használ

| Név | Mi ez |
|---|---|
| `x`, `y`, `width`, `height` | A helye a szülőben. Kösse őket (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), hogy megmaradjanak. |
| `visible` | Rajzolódik-e és elérhető-e ő és a gyermekei. |
| `can_focus` | Megkapja-e a billentyűzetet; a `focus()` adja meg neki. |
| `tooltip` | Amit az egér rajta pihenve mutat; a `tooltip_at(x, y)` olyan widgethez, amely több dolgot rajzol. |
| `inline_style`, `merge_style()` | A saját deklarációi, a stíluslapé fölött. A `style` mindkettőből számított. |
| `parts`, `part_style(name, **states)` | A darabok, amelyeket saját megjelenéssel rajzol, és hogy egy-egy állapotban hogyan néz ki mindegyik. |
| `default_height` | A magassága, ha nincs megadva. |
| `render(surface)` | Kirajzolja, a saját koordinátáiban. |
| `mounted()`, `unmounting()` | Amikor csatlakozik egy élő fához, és amikor elhagyja: itt indulnak és állnak le az effektek és az időzítők. |
| `on_key`, `on_mouse_click`, `on_<event>` | Kezelők, mind `async`; a `True` azt jelenti, hogy kezelve. |
| `keys` | Egy billentyűtábla, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | A gyermekei. |
| `emit(event)` | Eseményt bocsát ki önmagának és az őseinek. |

## Lásd még

- [`Widget` a könyvtári referenciában](../../../reference/navkit/widget.md#widget)
- [Control](control.md), mindennek az alapja, ami egy párbeszédablakban fókuszt kaphat
- [Widgetek Pythonból](../11-widgets-from-python.md) és [Stíluslapok](../06-stylesheets.md)
