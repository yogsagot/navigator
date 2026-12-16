<!-- source: 1c0cf3dcafd1 -->
# Desktop

Penjireleriň ýaşaýan gatlagy: Turbo Vision-yň `TDeskTop`-y, onuň fony bolmazdan. Ol penjireleriň tertibini saklaýar (iň ýokarkysynda klawiatura bar), olary 1-den 9-a çenli belgileýär we penjire buýruklaryny işledýär: ulaltmak, indiki, ýapmak, ýanaşyk ýerleşdirmek, basgançak edip ýerleşdirmek, sanaw. Iş stoly özi hiç zat çyzmaýar, şonuň üçin onuň arkasynda näme bar bolsa, penjireleriň arasynda görünýär; bu ýerde ol DOS Navigator-yň iş stolunyň nagşydyr.

![Iş stolunda biri-biriniň üstüne düşýän iki penjire, ikinjisi ýokarda we işjeň](../../en/widgets/shots/desktop.svg)

## Belgilemede

Iş stolunyň çagalary hökmünde yglan edilen penjireler başdan onuň üstünde bolýar, tertip boýunça belgilenýär; soňkusy ýokarda. Olaryň gönüburçluklary ulanyjynyň üýtgedýän ýagdaýy, şonuň üçin olar `=` bilen berilýär, hiç haçan baglanmaýar.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Iş stolyny penjireleriň gidip biljek ýerinde ýerleşdiriň, adatça menýu zolagy bilen düwme zolagynyň arasyndaky zolagy dolduryp; onuň ölçegini ony ýerleşdirýän baglaýar, ol kiçelende bolsa her penjire yzyna onuň üstüne çekilýär.

## Python-da

`open()` penjiräni ýokarda goşýar, oňa belgi berýär we klawiaturany berýär:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Soňra, programma işläp durka:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Häsiýetler we metodlar

| At | Näme |
|---|---|
| `active_window` | Klawiatura degişli bolan iň ýokarky penjire; boş iş stolunda `None`. Reaktiw. |
| `open_windows` | Penjireler gelen tertibinde, biri açylanda ýa-da ýapylanda çalşylýan tuple. Reaktiw: olary sanawda görkezmek üçin oňa baglaň. |
| `open(window)` | Penjiräni ýokarda goýýar, oňa belgi berýär we klawiaturany berýär. |
| `activate(window)` | Penjiräni ýokary galdyrýar we oňa klawiaturasy soňky gezek bolan dolandyryş elementini yzyna berýär. |
| `close_window(window)` | Penjiräni aýyrýar; indikisi işjeňleşdirilýär we belgiler boşluksyz täzeden tertiplenýär. |
| `windows()` | Penjireler, aşakdan ýokaryk. |
| `window_numbered(n)` | Bar bolsa, *n* belgili penjire. |
| `next_window()`, `previous_window()` | Indiki ýa-da öňki penjiräni işjeňleşdirýär. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator-yň *Penjire > Ýanaşyk*, *Basgançak* we *Hemmesini ýapmak* buýruklary. |

## Wakalar we düwmeler

| Waka | Haçan |
|---|---|
| `OpenedEvent` | Programma işläp durka penjire açyldy. |
| `EmptiedEvent` | Soňky penjire ýapyldy. |

| Düwme | Näme edýär |
|---|---|
| Ctrl+F5 | Işjeň penjiräniň ölçegini üýtgedýär ýa-da ony süýşürýär |
| Alt+Z | Işjeň penjiräni ulaldýar |
| F9, Shift+F9 | Indiki ýa-da öňki penjire |
| Ctrl+F4 | Işjeň penjiräni ýapýar |
| Alt+0, Win+0 | Penjireleriň sanawy |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Şol belgili penjire |

Düwmeler iş stolyna işjeň penjiräniň öz çagalaryndan soň ýetýär, şonuň üçin penjire birini özi üçin alyp biler.

## Şeýle hem serediň

- [`Desktop` kitaphana salgylanmasynda](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Penjireler we menýular](../10-windows-and-menus.md)
