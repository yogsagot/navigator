<!-- source: 224a1c60d88c -->
# Panduan pemrograman

Setiap panduan sedikit prosanya dan banyak kodenya. Bacalah secara berurutan pada kali pertama: setiap panduan
dibangun di atas panduan-panduan sebelumnya. Nama-nama ditautkan ke [referensi pustaka](../../reference/README.md).

## navkit: inti aplikasi

1. [Ikhtisar](01-overview.md) -- tiga lapisan, repositori, aplikasi pertama
2. [Event loop](02-event-loop.md) -- satu loop asyncio, batch, efek, frame, task dan thread
3. [Widget](03-widgets.md) -- geometri, menggambar, fokus, masukan, pohon widget dan siklus hidupnya
4. [Nilai reaktif](04-reactive.md) -- `reactive`, `computed`, `effect` dan binding
5. [Peristiwa, perintah dan tombol](05-events-commands-keys.md) -- memancarkan peristiwa, perintah, tabel tombol,
   bilah tombol
6. [Stylesheet](06-stylesheets.md) -- `.nss`, kaskade, bagian (part) dan properti gaya

## navml: markup dan pustaka widget

7. [Bahasa `.nml`](07-nml-syntax.md) -- sebuah dokumen dari atas sampai bawah
8. [Komponen](08-components.md) -- bagian markup dan bagian Python, `navml build`, mixin
9. [Kotak dialog dan kontrol](09-dialogs-and-controls.md) -- membangun kotak dialog, menjalankannya, membaca
   jawabannya
10. [Jendela dan menu](10-windows-and-menus.md) -- desktop, jendela, bilah menu, menu konteks
11. [Widget dari Python](11-widgets-from-python.md) -- membuat, mengubah, mengikat, menghapus dan menutup lewat kode
12. [Basis data](12-database.md) -- model, kueri dan dokumen model
13. [Terjemahan dan teks kanan ke kiri](13-i18n.md) -- `tr`, katalog, menggambar teks dengan cara yang aman untuk bidi

[Galeri widget](widgets/README.md) memiliki satu halaman untuk setiap widget bersama: sebuah gambar, markup-nya, hal
yang sama dalam Python, properti dan tombolnya.

## Navigator: pengelola berkas

14. [Di dalam Navigator](14-navigator-app.md) -- aplikasi, panel, perintah, pengaturan, operasi berkas, drive
15. [Menulis plugin](15-plugins.md) -- sebuah plugin dari `plugin.toml` sampai perintah yang terdaftar
16. [Pengujian](16-testing.md) -- menjalankan aplikasi secara headless dan memeriksanya dengan assert
17. [Memperluas editor dan penampil](17-editor-extensions.md) -- ekstensi editor dan tandanya, perintah pada editor,
    panel di samping teks, merender seperti F3
