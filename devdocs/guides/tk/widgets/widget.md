<!-- source: c7cb46934b2d -->
# Widget

navkit-iň esasy klasy, ekrandaky her zat şudyr: ene widjetindäki gönüburçluk, çagalary, stil tablisasyndan stili we ony çyzýan `render`-i bilen. Öz widjetiňiz öz ýagdaýyny `reactive` meýdanlar hökmünde yglan edýän we olary çyzýan kiçi klasdyr; olaryň birini üýtgedýän her zat ony täzeden çyzýar.

![Öz widjeti bilen çyzylan üç dereje ölçeýji: CPU, Memory we Disk](../../en/widgets/shots/widget.svg)

## Belgilemede

Köküniň esasy klasy bolmadyk, `Name:`, resminama `Widget`-den gelip çykýar. Belgileme widjeti beýlekilerden gurýar; özüni özi çyzýan widjet muny el bilen ýazylan ýarymynyň `render`-inde edýär.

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

## Python-da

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

Ýönekeý `Widget` kiçi klasy diňe esasy klasyň açar sözli argumentlerini alýar (geometriýa, `parent`, `inline_style`): onuň öz reaktiw meýdanlaryna ol döredilenden soň baha berilýär. Belgileme komponenti we [Control](control.md) özleriniňkileri hem açar sözli argument hökmünde alýar. Ýönekeý `Widget` taraplarynyň biri baglanmasa, çagalaryny öz ölçegine ýerleşdirýär: `pin_rect` dördüsini hem baglaýar.

Stil tablisasy täze klasy onuň ady boýunça, bölekleri bolsa `::`-den soň stillendirýär:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Tekst hiç haçan öýjükme-öýjük däl-de, `draw_text` ýa-da `draw_runs` bilen çyzylýar, şonda ýewreý we arap dilleri dogry tertipde çykýar.

## Kiçi klas nämäni ulanýar

| At | Näme |
|---|---|
| `x`, `y`, `width`, `height` | Onuň ene widjetindäki ýeri. Olary saklamak üçin baglaň (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`). |
| `visible` | Onuň we çagalarynyň çyzylýandygy we olara ýetilýändigi. |
| `can_focus` | Onuň klawiaturany alýandygy; `focus()` ony berýär. |
| `tooltip` | Syçan onuň üstünde saklananda görkezilýän zat; birnäçe zady çyzýan widjet üçin `tooltip_at(x, y)`. |
| `inline_style`, `merge_style()` | Onuň öz yglanlary, stil tablisasynyňkylaryň üstünden. `style` ikisinden hasaplanýar. |
| `parts`, `part_style(name, **states)` | Onuň öz aýratyn görnüşinde çyzýan bölekleri we olaryň her biriniň bir ýagdaýda nähili görünýändigi. |
| `default_height` | Beýiklik berilmedik ýagdaýynda onuň beýikligi. |
| `render(surface)` | Ony öz koordinatalarynda çyzýar. |
| `mounted()`, `unmounting()` | Onuň janly agaja goşulýan we ondan çykýan wagty: effektler we taýmerler şu ýerde başlaýar we durýar. |
| `on_key`, `on_mouse_click`, `on_<event>` | Işleýjiler, hemmesi `async`; `True` işlendi diýmekdir. |
| `keys` | Düwme tablisasy, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Onuň çagalary. |
| `emit(event)` | Wakany oňa we onuň ata-babalaryna iberýär. |

## Şeýle hem serediň

- [`Widget` kitaphana salgylanmasynda](../../../reference/navkit/widget.md#widget)
- [Control](control.md), dialog penjiresiniň fokuslap bilýän ähli zadynyň esasy klasy
- [Python-dan widjetler](../11-widgets-from-python.md) we [Stil tablisalary](../06-stylesheets.md)
