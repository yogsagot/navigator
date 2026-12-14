<!-- source: 7ab097e11283 -->
# Window

Jendela berbingkai di atas sebuah [Desktop](desktop.md) yang dapat diseret, diubah ukurannya, diperbesar dan ditutup
oleh pengguna: `TWindow` milik Turbo Vision. Jendela-jendela saling tumpang tindih; yang teratas aktif dan memegang
papan ketik.

![Jendela berjudul "Bookmarks" yang berisi sebuah daftar](../../en/widgets/shots/window.svg)

## Dalam markup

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

Persegi panjangnya adalah state: menyeret, mengubah ukuran, dan memperbesar menetapkan `x`, `y`, `width` dan
`height`, jadi berikan nilai awalnya dengan `=`, jangan pernah dengan binding.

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

Jendela ditampilkan dengan membukanya di sebuah desktop, yang memberinya nomor, menaruhnya di paling atas dan
memberinya papan ketik:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `title` | `""` | Ditampilkan di tengah tepi atas. |
| `number` | `0` | Tempatnya dalam Win+1 .. Win+9 dan strip jendela; desktop yang memberikannya. |
| `closable` | `True` | Apakah ikon `[■]` digambar dan menutupnya. |
| `zoomable` | `True` | Apakah ikon `[↑]` digambar dan klik ganda pada judul memperbesarnya. |
| `resizable` | `True` | Apakah sudut kanan bawah menjadi pegangan pengubah ukuran. |
| `tileable` | `True` | Apakah *Jendela > Ubin* dan *Bertumpuk* menatanya. |
| `min_width`, `min_height` | `16`, `6` | Ukuran terkecil yang dapat dihasilkan pengubahan ukuran. |
| `zoomed` | `False` | Mengisi seluruh desktop; diubah oleh `toggle_zoom()`, tidak pernah diikat. |
| `first_focus` | `None` | Kontrol yang menerima papan ketik setiap kali jendela menjadi aktif. |
| `local_menu` | `None` | Menu yang dibuka di atasnya oleh klik kanan atau Shift+F10; lihat [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Apa yang ditampilkan F1 selama jendela aktif. |

Jendela yang memiliki sesuatu yang bisa hilang menjawab `True` dari `must_ask()` dan bertanya di `ask_to_close()`;
ikon tutup, Ctrl+F4, *Tutup semua* dan keluar dari aplikasi melewati keduanya.

## Tombol

Tombol-tombol desktop bekerja pada jendela yang aktif:

| Tombol | Fungsinya |
|---|---|
| Ctrl+F5 | Ukuran dan posisi: panah memindahkan, Shift+panah mengubah ukuran, Enter menyimpan, Esc membatalkan |
| Alt+Z | Memperbesar, atau kembali |
| F9, Shift+F9 | Jendela berikutnya atau sebelumnya |
| Ctrl+F4 | Menutup |
| Alt+0 | Daftar jendela ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Jendela dengan nomor itu |

Menyeret judul memindahkannya, menyeret pegangan mengubah ukurannya, klik pada `[■]` menutupnya.

## Lihat juga

- [`Window` di referensi pustaka](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Jendela dan menu](../10-windows-and-menus.md)
