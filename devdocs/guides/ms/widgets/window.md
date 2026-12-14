<!-- source: 7ab097e11283 -->
# Window

Tetingkap berbingkai pada sebuah [Desktop](desktop.md) yang boleh diseret, diubah saiz, dizum dan ditutup oleh pengguna: `TWindow` Turbo Vision. Tetingkap-tetingkap bertindih; yang paling atas aktif dan memegang papan kekunci.

![Tetingkap bertajuk "Bookmarks" yang memuatkan sebuah senarai](../../en/widgets/shots/window.svg)

## Dalam penanda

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

Segi empat itu ialah keadaan: seretan, ubah saiz dan zum menetapkan `x`, `y`, `width` dan `height`, jadi berikan nilai permulaannya dengan `=`, jangan sekali-kali dengan ikatan.

## Dalam Python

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

Tetingkap ditunjukkan dengan membukanya pada desktop, yang memberinya nombor, meletakkannya di atas dan memberinya papan kekunci:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `title` | `""` | Ditunjukkan di tengah tepi atas. |
| `number` | `0` | Tempatnya dalam Win+1 .. Win+9 dan jalur tetingkap; diberikan oleh desktop. |
| `closable` | `True` | Sama ada ikon `[■]` dilukis dan menutupnya. |
| `zoomable` | `True` | Sama ada ikon `[↑]` dilukis dan klik dua kali pada tajuk mengezumnya. |
| `resizable` | `True` | Sama ada penjuru kanan bawah ialah pemegang. |
| `tileable` | `True` | Sama ada *Tetingkap > Jubin* dan *Lata* menyusunnya. |
| `min_width`, `min_height` | `16`, `6` | Saiz terkecil yang boleh dihasilkan oleh ubah saiz. |
| `zoomed` | `False` | Memenuhi seluruh desktop; ditogol oleh `toggle_zoom()`, tidak pernah diikat. |
| `first_focus` | `None` | Kawalan yang menerima papan kekunci setiap kali tetingkap menjadi aktif. |
| `local_menu` | `None` | Menu yang dibuka di atasnya oleh klik kanan atau Shift+F10; lihat [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Apa yang ditunjukkan oleh F1 selagi ia aktif. |

Tetingkap yang ada sesuatu untuk hilang menjawab `True` daripada `must_ask()` dan bertanya dalam `ask_to_close()`; ikon tutup, Ctrl+F4, *Tutup semua* dan keluar daripada aplikasi melalui kedua-duanya.

## Kekunci

Kekunci desktop bertindak pada tetingkap yang aktif:

| Kekunci | Fungsinya |
|---|---|
| Ctrl+F5 | Saiz dan pindah: anak panah memindahkan, Shift+anak panah mengubah saiz, Enter menyimpan, Esc membatalkan |
| Alt+Z | Zum, atau kembali |
| F9, Shift+F9 | Tetingkap seterusnya atau sebelumnya |
| Ctrl+F4 | Tutup |
| Alt+0 | Senarai tetingkap ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Tetingkap bernombor itu |

Seretan pada tajuk memindahkannya, seretan pada pemegang mengubah saiznya, klik pada `[■]` menutupnya.

## Lihat juga

- [`Window` dalam rujukan pustaka](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Tetingkap dan menu](../10-windows-and-menus.md)
