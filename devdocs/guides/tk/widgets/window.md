<!-- source: 7ab097e11283 -->
# Window

[Desktop](desktop.md)-daky, ulanyjynyň süýräp, ölçegini üýtgedip, ulaldyp we ýapyp bilýän çarçuwaly penjire:
Turbo Vision-yň `TWindow`-y. Penjireler biri-biriniň üstüne düşýär; iň ýokarkysy işjeň we klawiatura onda.

![Içinde sanaw bolan "Bookmarks" atly penjire](../../en/widgets/shots/window.svg)

## Belgilemede

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 12
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

Gönüburçluk ýagdaýdyr: süýremek, ölçegini üýtgetmek we ulaltmak `x`, `y`, `width` we `height` häsiýetlerine baha
berýär, şonuň üçin olara `=` bilen başlangyç baha beriň, hiç haçan baglama bilen däl.

## Python-da

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Penjire iş stolunda açylyp görkezilýär, iş stoly oňa belgi berýär, ony iň ýokary goýýar we oňa klawiaturany berýär:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `title` | `""` | Ýokarky gyrada ortada görkezilýär. |
| `number` | `0` | Onuň Win+1 .. Win+9-daky we penjireler zolagyndaky orny; ony iş stoly berýär. |
| `closable` | `True` | `[■]` nyşanynyň çyzylýandygy we ony ýapýandygy. |
| `zoomable` | `True` | `[↑]` nyşanynyň çyzylýandygy we sözbaşa iki gezek basmagyň ulaldýandygy. |
| `resizable` | `True` | Aşaky sag burçuň tutawaçdygy. |
| `tileable` | `True` | *Penjire > Ýanaşyk* we *Basgançak* buýruklarynyň ony ýerleşdirýändigi. |
| `min_width`, `min_height` | `16`, `6` | Ölçegini üýtgetmegiň ony kiçeldip bilýän iň kiçi ölçegi. |
| `zoomed` | `False` | Bütin iş stolunyň doldurylýandygy; `toggle_zoom()` bilen üýtgedilýär, hiç haçan baglanmaýar. |
| `first_focus` | `None` | Penjire her gezek işjeň bolanda klawiaturanyň geçýän dolandyryş elementi. |
| `local_menu` | `None` | Sag basyşyň ýa-da Shift+F10-yň onuň üstünde açýan menýusy; [ContextMenu](context-menu.md)-a serediň. |
| `help_topic` | `""` | Ol işjeň wagty F1-iň görkezýän zady. |

Ýitirip biljek zady bolan penjire `must_ask()`-den `True` gaýtarýar we `ask_to_close()`-da soraýar; ýapmak nyşany,
Ctrl+F4, *Hemmesini ýapmak* we programmadan çykmak olaryň üsti bilen geçýär.

## Düwmeler

Iş stolunyň düwmeleri işjeň penjirä täsir edýär:

| Düwme | Näme edýär |
|---|---|
| Ctrl+F5 | Ölçeg we ýer: oklar süýşürýär, Shift+oklar ölçegi üýtgedýär, Enter saklaýar, Esc yzyna gaýtarýar |
| Alt+Z | Ulaldýar ýa-da yzyna gaýtarýar |
| F9, Shift+F9 | Indiki ýa-da öňki penjire |
| Ctrl+F4 | Ýapýar |
| Alt+0 | Penjireler sanawy ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Şol belgili penjire |

Sözbaşyny süýremek ony süýşürýär, tutawajy süýremek ölçegini üýtgedýär, `[■]` nyşanyna basmak ony ýapýar.

## Şeýle hem serediň

- [`Window` kitaphana salgylanmasynda](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Penjireler we menýular](../10-windows-and-menus.md)
