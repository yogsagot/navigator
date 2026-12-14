<!-- source: c7cb46934b2d -->
# Widget

Osnovni razred knjižnice navkit, ki je vse na zaslonu: pravokotnik v staršu, z otroki, slogom iz slogovne datoteke
in metodo `render`, ki ga izriše. Lasten gradnik je podrazred, ki svoje stanje deklarira kot polja `reactive` in jih
izriše; karkoli spremeni eno od njih, ga ponovno izriše.

![Trije merilniki ravni, ki jih izriše lasten gradnik: CPU, Memory in Disk](../../en/widgets/shots/widget.svg)

## V oznakah

Dokument, katerega koren nima osnovnega razreda, `Name:`, izhaja iz `Widget`. Oznake sestavijo gradnik iz drugih;
gradnik, ki se izriše sam, to stori v metodi `render` svoje ročno napisane polovice.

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

Navaden podrazred `Widget` sprejme le ključne argumente osnovnega razreda (geometrijo, `parent`, `inline_style`):
njegova lastna reaktivna polja se dodelijo, ko je ustvarjen. Komponenta iz oznak in [Control](control.md) svoja
sprejmeta tudi kot ključne argumente. Navaden `Widget` svoje otroke razporedi v lastno velikost, razen če je katera
stran vezana: `pin_rect` veže vse štiri.

Slogovna datoteka nov razred oblikuje po njegovem imenu, njegove dele pa za `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Besedilo se izriše z `draw_text` ali `draw_runs`, nikoli celico za celico, da hebrejščina in arabščina prideta ven v
pravem vrstnem redu.

## Kaj podrazred uporablja

| Ime | Kaj je |
|---|---|
| `x`, `y`, `width`, `height` | Njegovo mesto v staršu. Vežite jih (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`), da jih ohranite. |
| `visible` | Ali se on in njegovi otroci izrišejo in so dosegljivi. |
| `can_focus` | Ali prevzame tipkovnico; `focus()` mu jo da. |
| `tooltip` | Kar pokaže miška, ki počiva na njem; `tooltip_at(x, y)` za gradnik, ki izriše več stvari. |
| `inline_style`, `merge_style()` | Njegove lastne deklaracije, nad tistimi iz slogovne datoteke. `style` se izračuna iz obojih. |
| `parts`, `part_style(name, **states)` | Kosi, ki jih izriše vsakega v svojem videzu, in kako je vsak videti v nekem stanju. |
| `default_height` | Njegova višina, kadar ni podana nobena. |
| `render(surface)` | Ga izriše, v njegovih lastnih koordinatah. |
| `mounted()`, `unmounting()` | Ko se pridruži živemu drevesu in ko ga zapusti: tu se zaženejo in ustavijo učinki in časovniki. |
| `on_key`, `on_mouse_click`, `on_<event>` | Obravnavalniki, vsi `async`; `True` pomeni obravnavano. |
| `keys` | Tabela tipk, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Njegovi otroci. |
| `emit(event)` | Odda dogodek njemu in njegovim prednikom. |

## Glejte tudi

- [`Widget` v referenčnem priročniku knjižnice](../../../reference/navkit/widget.md#widget)
- [Control](control.md), osnova vsega, kar lahko pogovorno okno fokusira
- [Gradniki iz Pythona](../11-widgets-from-python.md) in [Slogovne datoteke](../06-stylesheets.md)
