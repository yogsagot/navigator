<!-- source: 7ab097e11283 -->
# Window

Bir [Desktop](desktop.md) üzerinde, kullanıcının sürükleyebildiği, boyutlandırabildiği, büyütebildiği ve kapatabildiği çerçeveli bir pencere: Turbo Vision'ın `TWindow`'u. Pencereler örtüşür; en üstteki etkindir ve klavyeye sahiptir.

![İçinde bir liste bulunan, "Bookmarks" başlıklı bir pencere](../../en/widgets/shots/window.svg)

## İşaretleme dilinde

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

Dikdörtgen bir durumdur: sürükleme, boyutlandırma ve büyütme `x`, `y`, `width` ve `height`'a değer atar; bu yüzden onlara bir bağlamayla değil, `=` ile başlangıç değerleri verin.

## Python'da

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

Bir pencere bir masaüstünde açılarak gösterilir; masaüstü onu numaralar, en üste koyar ve klavyeyi ona verir:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Özellikler

| Özellik | Varsayılan | Nedir |
|---|---|---|
| `title` | `""` | Üst kenarda ortalanmış olarak gösterilir. |
| `number` | `0` | Win+1 .. Win+9 ve pencere şeridindeki yeri; masaüstü verir. |
| `closable` | `True` | `[■]` simgesinin çizilip çizilmediği ve pencereyi kapatıp kapatmadığı. |
| `zoomable` | `True` | `[↑]` simgesinin çizilip çizilmediği ve başlığa çift tıklamanın pencereyi büyütüp büyütmediği. |
| `resizable` | `True` | Sağ alt köşenin bir tutamaç olup olmadığı. |
| `tileable` | `True` | *Pencere > Döşe* ve *Kademe*'nin onu düzenleyip düzenlemediği. |
| `min_width`, `min_height` | `16`, `6` | Bir boyutlandırmanın onu küçültebileceği en küçük boyut. |
| `zoomed` | `False` | Bütün masaüstünü doldurması; `toggle_zoom()` ile değiştirilir, hiçbir zaman bağlanmaz. |
| `first_focus` | `None` | Pencere her etkin olduğunda klavyenin gittiği denetim öğesi. |
| `local_menu` | `None` | Üzerinde sağ tıklamanın ya da Shift+F10'un açtığı menü; bkz. [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Pencere etkinken F1'in gösterdiği. |

Kaybedecek bir şeyi olan bir pencere `must_ask()`'ten `True` döndürür ve `ask_to_close()` içinde sorar; kapatma simgesi, Ctrl+F4, *Tümünü kapat* ve çıkış bunlardan geçer.

## Tuşlar

Masaüstünün tuşları etkin pencereye etki eder:

| Tuş | Ne yapar |
|---|---|
| Ctrl+F5 | Boyutlandır ve taşı: oklar taşır, Shift+oklar boyutlandırır, Enter korur, Esc geri alır |
| Alt+Z | Büyütür ya da eski hâline döndürür |
| F9, Shift+F9 | Sonraki ya da önceki pencere |
| Ctrl+F4 | Kapatır |
| Alt+0 | Pencere listesi ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | O numaradaki pencere |

Başlıktan sürüklemek pencereyi taşır, tutamaçtan sürüklemek boyutlandırır, `[■]`'ye tıklamak kapatır.

## Ayrıca bakınız

- [`Window`, kütüphane başvurusunda](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Pencereler ve menüler](../10-windows-and-menus.md)
