<!-- source: 9c2100ae9b4a -->
# Tooltip

Widjetiň `tooltip`-iniň görkezilýän gutusy: syçan maslahaty bolan widjetiň üstünde saklananda navkit ony syçan görkezijisiniň ýanynda görkezýär we indiki girizmede aýyrýar. Shift+F11 klawiaturanyň duran ýeriniň maslahatyny görkezýär: syçan görkezijisiniň saklanandygyny habar bermeýän terminal üçin we syçana el uzatmaýanlar üçin. Teksti siz berýärsiňiz; gutyny programma ýasaýar.

![Ikinji belgi gutusy fokusda bolan dialog penjiresi, onuň aşagynda maslahaty görkezilen](../../en/widgets/shots/tooltip.svg)

## Belgilemede

`tooltip` her widjetiň häsiýeti, şonuň üçin widjet nirede yglan edilse-de, ol bir setirdir:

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

Klaster her element üçin bir maslahat alýar (`tooltips`); maslahaty bolmadyk element klasteriň öz `tooltip`-ini görkezýär. Maslahaty bolmadyk widjet maslahaty bolan iň ýakyn ata-babasynyň aýdýanyny görkezýär.

## Python-da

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

Surat ikinji belgi gutusynda basylan Shift+F11: `app.show_focus_tooltip()` şol bir zady koddan edýär. Birnäçe zady çyzýan widjet `tooltip_at(x, y)`-ni täzeden kesgitläp, ýere görä jogap berýär we olaryň arasynda klawiaturanyň nirededigini `tooltip_anchor()` bilen aýdýar:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Maslahatdaky düwmeler

Ýönekeý setir bolşy ýaly, tildeleri bilen bilelikde görkezilýär, şonuň üçin ýoly hiç haçan ekranlamak gerek däl. Düwmäni maslahatyň `key` reňkinde tapawutlandyrmak üçin teksti ony `Markup` edýän `with_keys` bilen guruň:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Häsiýetler

| Islendik widjetde | Näme |
|---|---|
| `tooltip` | Syçan onuň üstünde saklananda görkezilýän zat; hiç zat üçin `""`. |
| `tooltip_passes` | Özüniňki bolmasa, ata-babalaryna jogap bermäge rugsat berýärmi. Sanawyň aýlaýyş zolagynda `False`. |
| `tooltip_at(x, y)` | Öz koordinatalaryndaky nokatdaky maslahat: täzeden kesgitlenmese, `tooltip`. |
| `tooltip_anchor()` | Shift+F11 üçin, onuň içinde klawiaturanyň nirededigi: karetka, ýogsa burç. |

| Programmada | Näme |
|---|---|
| `tooltip_delay` | Guty görkezilmezden öň syçan görkezijisiniň saklanýan millisekuntlary. |
| `show_focus_tooltip()` | Klawiaturanyň maslahatyny häzir görkezýär; ol ýok ýerinde `False`. |

`Tooltip` widjetiniň özüniň `text`-i (her `\n` bir setir) we `anchor`-y, syçan görkezijisiniň öýjügi bar. Ol özüni `anchor`-dan bir öýjük aşakda we sagda, gyradan geçjek ýerinde bolsa onuň çepinde ýa-da ýokarsynda ýerleşdirýär we ekrandan giň setirleri indiki setire geçirýär. Onuň `::key` bölegi `Markup`-da atlandyrylan düwmeleri reňkleýär.

## Şeýle hem serediň

- [`Tooltip` kitaphana salgylanmasynda](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), özi gidýän guty
- [Widget](widget.md), `tooltip` yglan edilýän ýer
