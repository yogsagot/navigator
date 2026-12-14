<!-- source: 1c0cf3dcafd1 -->
# Desktop

Ang layer na kinalalagyan ng mga window: ang `TDeskTop` ng Turbo Vision, wala ang background nito. Iniingatan nito ang
pagkakasunod-sunod ng mga window (ang nasa itaas ang may hawak ng keyboard), binibigyan sila ng numero mula 1 hanggang
9, at pinapatakbo ang mga utos ng window: i-zoom, susunod, isara, i-tile, i-cascade, ang listahan. Walang iginuguhit
ang desktop mismo, kaya kung ano ang nasa likod nito ay nakikita sa pagitan ng mga window; dito, iyon ang pattern ng
desktop ng DOS Navigator.

![Dalawang window na nagpapatong sa isang desktop, nasa itaas at aktibo ang pangalawa](../../en/widgets/shots/desktop.svg)

## Sa markup

Ang mga window na idineklara bilang mga child ng desktop ay naroon na mula sa simula, may numero ayon sa
pagkakasunod-sunod; ang huli ang nasa itaas. Ang kanilang mga rectangle ay state na binabago ng user, kaya ibinibigay
ang mga ito gamit ang `=`, hindi kailanman bina-bind.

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

Ilagay ang desktop kung saan maaaring pumunta ang mga window, kadalasang pinupuno ang bahagi sa pagitan ng menu bar at
key bar; ang laki nito ay bina-bind ng sinumang naglalagay nito, at hinihila pabalik dito ang bawat window kapag
lumiliit ito.

## Sa Python

Nagdaragdag ang `open()` ng window sa itaas, binibigyan ito ng numero at ng keyboard:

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

Pagkatapos, habang tumatakbo ang application:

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

## Mga property at method

| Pangalan | Ano ito |
|---|---|
| `active_window` | Ang window sa itaas, na may hawak ng keyboard; `None` sa walang lamang desktop. Reactive. |
| `open_windows` | Ang mga window ayon sa pagkakasunod ng pagdating nila, isang tuple na pinapalitan kapag may nagbubukas o nagsasara. Reactive: i-bind dito para ilista sila. |
| `open(window)` | Ilagay ang isang window sa itaas, bigyan ito ng numero at ng keyboard. |
| `activate(window)` | Iangat ang isang window at ibalik dito ang control na huling may hawak ng keyboard nito. |
| `close_window(window)` | Alisin ang isang window; ina-activate ang susunod at nagsasara ang puwang sa mga numero. |
| `windows()` | Ang mga window, mula ibaba hanggang itaas. |
| `window_numbered(n)` | Ang window na may numerong *n*, kung mayroon. |
| `next_window()`, `previous_window()` | I-activate ang susunod o naunang window. |
| `tile()`, `cascade()`, `close_all()` | Ang *Window > I-tile*, *I-cascade* at *Isara lahat* ng DOS Navigator. |

## Mga event at key

| Event | Kailan |
|---|---|
| `OpenedEvent` | May binuksang window habang tumatakbo ang application. |
| `EmptiedEvent` | Naisara ang huling window. |

| Key | Ginagawa nito |
|---|---|
| Ctrl+F5 | Baguhin ang laki o ilipat ang aktibong window |
| Alt+Z | I-zoom ang aktibong window |
| F9, Shift+F9 | Ang susunod o naunang window |
| Ctrl+F4 | Isara ang aktibong window |
| Alt+0, Win+0 | Ang listahan ng mga window |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Ang window na may numerong iyon |

Umaabot ang mga key sa desktop pagkatapos ng sariling mga child ng aktibong window, kaya maaaring kunin ng isang window
ang isa para sa sarili nito.

## Tingnan din

- [`Desktop` sa sanggunian ng library](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Mga window at menu](../10-windows-and-menus.md)
