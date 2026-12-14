<!-- source: 7ab097e11283 -->
# Window

İstifadəçinin sürükləyə, ölçüsünü dəyişə, böyüdə və bağlaya bildiyi, [Desktop](desktop.md) üzərində çərçivəli pəncərə: Turbo Vision-un `TWindow`-u. Pəncərələr bir-birini örtür; ən üstdəki aktivdir və klaviatura ondadır.

!["Bookmarks" başlıqlı, siyahı saxlayan pəncərə](../../en/widgets/shots/window.svg)

## Nişanlamada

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

Düzbucaqlı vəziyyətdir: sürükləmə, ölçü dəyişmə və böyütmə `x`, `y`, `width` və `height`-ə qiymət mənimsədir, ona görə onlara bağlama ilə deyil, `=` ilə başlanğıc qiymət verin.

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

Pəncərə masaüstündə açılmaqla göstərilir; masaüstü onu nömrələyir, ən üstə qoyur və klaviaturanı ona verir:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Xassələr

| Xassə | Standart | Nədir |
|---|---|---|
| `title` | `""` | Yuxarı kənarda mərkəzdə göstərilir. |
| `number` | `0` | Onun Win+1 .. Win+9 və pəncərə zolağındakı yeri; onu masaüstü verir. |
| `closable` | `True` | `[■]` ikonunun çəkilib-çəkilmədiyi və onu bağlayıb-bağlamadığı. |
| `zoomable` | `True` | `[↑]` ikonunun çəkilib-çəkilmədiyi və başlığa cüt klikin onu böyüdüb-böyütmədiyi. |
| `resizable` | `True` | Sağ aşağı küncün tutacaq olub-olmadığı. |
| `tileable` | `True` | *Pəncərə > Düz* və *Pilləli* əmrlərinin onu düzüb-düzmədiyi. |
| `min_width`, `min_height` | `16`, `6` | Ölçü dəyişmənin onu edə biləcəyi ən kiçik ölçü. |
| `zoomed` | `False` | Bütün masaüstünü doldurması; `toggle_zoom()` ilə dəyişdirilir, heç vaxt bağlama ilə verilmir. |
| `first_focus` | `None` | Pəncərə hər dəfə aktiv olanda klaviaturanın getdiyi idarəetmə elementi. |
| `local_menu` | `None` | Sağ klikin və ya Shift+F10-un onun üzərində açdığı menyu; bax: [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Pəncərə aktiv olarkən F1-in göstərdiyi. |

İtirəcək bir şeyi olan pəncərə `must_ask()`-dən `True` qaytarır və `ask_to_close()`-da soruşur; bağlama ikonu, Ctrl+F4, *Hamısını bağla* və çıxış onlardan keçir.

## Düymələr

Masaüstünün düymələri aktiv pəncərəyə təsir edir:

| Düymə | Nə edir |
|---|---|
| Ctrl+F5 | Ölçü və yer: oxlar yerini dəyişir, Shift+oxlar ölçüsünü, Enter saxlayır, Esc geri qaytarır |
| Alt+Z | Böyüdür və ya geri qaytarır |
| F9, Shift+F9 | Növbəti və ya əvvəlki pəncərə |
| Ctrl+F4 | Bağlayır |
| Alt+0 | Pəncərələrin siyahısı ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Həmin nömrəli pəncərə |

Başlığı sürükləmək onu yerindən tərpədir, tutacağı sürükləmək ölçüsünü dəyişir, `[■]`-ə klik onu bağlayır.

## Həmçinin baxın

- [`Window` kitabxana arayışında](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Pəncərələr və menyular](../10-windows-and-menus.md)
