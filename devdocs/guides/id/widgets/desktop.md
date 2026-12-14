<!-- source: 1c0cf3dcafd1 -->
# Desktop

Lapisan tempat jendela-jendela berada: `TDeskTop` dari Turbo Vision, tanpa latar belakangnya. Ia menyimpan urutan
jendela (yang paling atas memegang papan ketik), menomorinya dari 1 sampai 9, dan menjalankan perintah jendela:
memperbesar, berikutnya, menutup, ubin, bertumpuk, daftar jendela. Desktop tidak menggambar apa pun sendiri, sehingga
apa pun yang ada di belakangnya tampak di antara jendela-jendela; di sini itu adalah pola desktop DOS Navigator.

![Dua jendela yang saling tumpang-tindih di desktop, yang kedua di atas dan aktif](../../en/widgets/shots/desktop.svg)

## Dalam markup

Jendela yang dideklarasikan sebagai anak desktop sudah ada di atasnya sejak awal, dinomori berurutan; yang terakhir
berada paling atas. Persegi panjangnya adalah keadaan yang diubah pengguna, sehingga diberikan dengan `=`, tidak
pernah diikat (bind).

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

Tempatkan desktop di area tempat jendela boleh berada, biasanya mengisi pita antara bilah menu dan bilah tombol;
ukurannya diikat oleh siapa pun yang menempatkannya, dan setiap jendela ditarik kembali ke atasnya ketika desktop
menyusut.

## Dalam Python

`open()` menambahkan jendela di paling atas, menomorinya, dan memberinya papan ketik:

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

Lalu, ketika aplikasi berjalan:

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

## Properti dan metode

| Nama | Artinya |
|---|---|
| `active_window` | Jendela paling atas, yang memegang papan ketik; `None` pada desktop kosong. Reaktif. |
| `open_windows` | Jendela-jendela menurut urutan kedatangannya, sebuah tuple yang diganti ketika satu jendela dibuka atau ditutup. Reaktif: ikat ke situ untuk mendaftarnya. |
| `open(window)` | Menaruh jendela di paling atas, menomorinya, dan memberinya papan ketik. |
| `activate(window)` | Menaikkan jendela dan mengembalikan kepadanya kontrol yang terakhir memegang papan ketiknya. |
| `close_window(window)` | Mengangkat sebuah jendela; jendela berikutnya diaktifkan dan nomor-nomornya dirapatkan. |
| `windows()` | Jendela-jendela, dari bawah ke atas. |
| `window_numbered(n)` | Jendela bernomor *n*, jika ada. |
| `next_window()`, `previous_window()` | Mengaktifkan jendela berikutnya atau sebelumnya. |
| `tile()`, `cascade()`, `close_all()` | *Jendela > Ubin*, *Bertumpuk* dan *Tutup semua* dari DOS Navigator. |

## Peristiwa dan tombol

| Peristiwa | Kapan |
|---|---|
| `OpenedEvent` | Sebuah jendela dibuka saat aplikasi berjalan. |
| `EmptiedEvent` | Jendela terakhir ditutup. |

| Tombol | Fungsinya |
|---|---|
| Ctrl+F5 | Mengubah ukuran atau memindahkan jendela aktif |
| Alt+Z | Memperbesar jendela aktif |
| F9, Shift+F9 | Jendela berikutnya atau sebelumnya |
| Ctrl+F4 | Menutup jendela aktif |
| Alt+0, Win+0 | Daftar jendela |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Jendela dengan nomor itu |

Tombol-tombol itu sampai ke desktop setelah anak-anak jendela aktif sendiri, sehingga sebuah jendela dapat mengambil
satu tombol untuk dirinya.

## Lihat juga

- [`Desktop` di referensi pustaka](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Jendela dan menu](../10-windows-and-menus.md)
