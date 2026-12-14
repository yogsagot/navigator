<!-- source: 1c0cf3dcafd1 -->
# Desktop

Pencerelerin üzerinde yaşadığı katman: Turbo Vision'ın `TDeskTop`'ı, arka planı olmadan. Pencerelerin sırasını tutar (en üstteki klavyeye sahiptir), onları 1'den 9'a numaralar ve pencere komutlarını yürütür: büyütme, sonraki, kapatma, döşeme, kademeleme, liste. Bir masaüstü kendisi hiçbir şey çizmez; bu yüzden arkasında ne varsa pencerelerin arasından görünür. Burada bu, DOS Navigator'ın masaüstü desenidir.

![Bir masaüstünde örtüşen iki pencere; ikincisi üstte ve etkin](../../en/widgets/shots/desktop.svg)

## İşaretleme dilinde

Bir masaüstünün alt öğeleri olarak bildirilen pencereler baştan onun üzerindedir ve sırayla numaralanır; sonuncusu en üsttedir. Dikdörtgenleri kullanıcının değiştirdiği bir durumdur; bu yüzden `=` ile verilir, asla bağlanmaz.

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

Masaüstünü pencerelerin gidebileceği yere, genellikle bir menü çubuğuyla bir tuş çubuğu arasındaki şeridi dolduracak biçimde yerleştirin; boyutunu onu yerleştiren bağlar ve masaüstü küçüldüğünde her pencere yeniden onun üzerine çekilir.

## Python'da

`open()` bir pencereyi en üste ekler, numaralar ve klavyeyi ona verir:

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

Sonra, uygulama çalışırken:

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

## Özellikler ve metotlar

| Ad | Nedir |
|---|---|
| `active_window` | Klavyeye sahip olan en üstteki pencere; boş bir masaüstünde `None`. Reaktif. |
| `open_windows` | Pencereler, geliş sıralarıyla; biri açıldığında ya da kapandığında yerine yenisi konan bir demet (tuple). Reaktif: listelemek için ona bağlanın. |
| `open(window)` | Bir pencereyi en üste koyar, numaralar ve klavyeyi ona verir. |
| `activate(window)` | Bir pencereyi öne çıkarır ve klavyeyi en son tutan denetim öğesine geri verir. |
| `close_window(window)` | Bir pencereyi kaldırır; sonraki etkinleşir ve numaralar kapanır. |
| `windows()` | Pencereler, alttan üste. |
| `window_numbered(n)` | Varsa *n* numaralı pencere. |
| `next_window()`, `previous_window()` | Sonraki ya da önceki pencereyi etkinleştirir. |
| `tile()`, `cascade()`, `close_all()` | DOS Navigator'ın *Pencere* menüsündeki *Döşe*, *Kademe* ve *Tümünü kapat*. |

## Olaylar ve tuşlar

| Olay | Ne zaman |
|---|---|
| `OpenedEvent` | Uygulama çalışırken bir pencere açıldı. |
| `EmptiedEvent` | Son pencere kapandı. |

| Tuş | Ne yapar |
|---|---|
| Ctrl+F5 | Etkin pencereyi boyutlandırır ya da taşır |
| Alt+Z | Etkin pencereyi büyütür |
| F9, Shift+F9 | Sonraki ya da önceki pencere |
| Ctrl+F4 | Etkin pencereyi kapatır |
| Alt+0, Win+0 | Pencerelerin listesi |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | O numaralı pencere |

Tuşlar masaüstüne etkin pencerenin kendi alt öğelerinden sonra ulaşır; böylece bir pencere bir tuşu kendisine alabilir.

## Ayrıca bakınız

- [`Desktop`, kütüphane başvurusunda](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Pencereler ve menüler](../10-windows-and-menus.md)
