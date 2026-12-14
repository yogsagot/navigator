<!-- source: 7ab097e11283 -->
# Window

Foydalanuvchi sudrashi, oʻlchamini oʻzgartirishi, kattalashtirishi va yopishi mumkin boʻlgan, [Desktop](desktop.md)
dagi ramkali oyna: Turbo Vision dagi `TWindow`. Oynalar bir-birini qoplaydi; eng yuqoridagisi faol boʻlib,
klaviatura unda.

!["Bookmarks" sarlavhali, roʻyxat saqlovchi oyna](../../en/widgets/shots/window.svg)

## Belgilashda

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

Toʻrtburchak -- holat: sudrash, oʻlchamni oʻzgartirish va kattalashtirish `x`, `y`, `width` va `height` ga qiymat
beradi, shuning uchun ularga bogʻlash bilan emas, `=` bilan boshlangʻich qiymat bering.

## Python da

<!-- shot: 50x12 -->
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

Oyna ish stolida ochilib koʻrsatiladi; ish stoli unga raqam beradi, uni eng yuqoriga qoʻyadi va unga klaviaturani
beradi:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `title` | `""` | Yuqori chetda markazda koʻrsatiladi. |
| `number` | `0` | Uning Win+1 .. Win+9 dagi va oynalar tasmasidagi oʻrni; uni ish stoli beradi. |
| `closable` | `True` | `[■]` belgisi chiziladimi va u oynani yopadimi. |
| `zoomable` | `True` | `[↑]` belgisi chiziladimi va sarlavhaga ikki marta bosish kattalashtiradimi. |
| `resizable` | `True` | Pastki oʻng burchak tutqichmi. |
| `tileable` | `True` | Oyna > Yonma-yon va Zinapoya uni joylashtiradimi. |
| `min_width`, `min_height` | `16`, `6` | Oʻlcham oʻzgartirish uni kichraytira oladigan eng kichik oʻlcham. |
| `zoomed` | `False` | Butun ish stolini egallaydimi; `toggle_zoom()` bilan almashtiriladi, hech qachon bogʻlanmaydi. |
| `first_focus` | `None` | Oyna har safar faol boʻlganda klaviatura oʻtadigan boshqaruv elementi. |
| `local_menu` | `None` | Uning ustida oʻng tugma bilan bosish yoki Shift+F10 ochadigan menyu; [ContextMenu](context-menu.md) ga qarang. |
| `help_topic` | `""` | Oyna faol boʻlganda F1 nimani koʻrsatadi. |

Yoʻqotadigan narsasi bor oyna `must_ask()` dan `True` qaytaradi va `ask_to_close()` da soʻraydi; yopish belgisi,
Ctrl+F4, Hammasini yopish va chiqish ular orqali oʻtadi.

## Tugmalar

Ish stolining tugmalari faol oynaga taʼsir qiladi:

| Tugma | Nima qiladi |
|---|---|
| Ctrl+F5 | Oʻlcham va joy: strelkalar siljitadi, Shift+strelkalar oʻlchamni oʻzgartiradi, Enter saqlaydi, Esc bekor qiladi |
| Alt+Z | Kattalashtiradi yoki avvalgi holatga qaytaradi |
| F9, Shift+F9 | Keyingi yoki oldingi oyna |
| Ctrl+F4 | Yopadi |
| Alt+0 | Oynalar roʻyxati ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Shu raqamli oyna |

Sarlavhani sudrash oynani siljitadi, tutqichni sudrash oʻlchamini oʻzgartiradi, `[■]` ga bosish uni yopadi.

## Shuningdek qarang

- [`Window` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Oynalar va menyular](../10-windows-and-menus.md)
