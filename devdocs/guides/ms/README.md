<!-- source: 224a1c60d88c -->
# Panduan pengaturcaraan

Setiap panduan ringkas pada prosanya dan panjang pada kodnya. Bacalah mengikut urutan pada kali pertama: setiap satu
dibina di atas panduan sebelumnya. Nama-nama dipautkan ke [rujukan pustaka](../../reference/README.md).

## navkit: teras aplikasi

1. [Gambaran keseluruhan](01-overview.md) -- tiga lapisan, repositori, aplikasi pertama
2. [Gelung peristiwa](02-event-loop.md) -- satu gelung asyncio, kelompok, kesan, bingkai, tugasan dan thread
3. [Widget](03-widgets.md) -- geometri, melukis, fokus, input, pepohon widget dan kitaran hayatnya
4. [Nilai reaktif](04-reactive.md) -- `reactive`, `computed`, `effect` dan ikatan
5. [Peristiwa, arahan dan kekunci](05-events-commands-keys.md) -- memancarkan peristiwa, arahan, jadual kekunci, bar
   kekunci
6. [Helaian gaya](06-stylesheets.md) -- `.nss`, lata, bahagian dan sifat gaya

## navml: penanda dan pustaka widget

7. [Bahasa `.nml`](07-nml-syntax.md) -- sebuah dokumen dari atas ke bawah
8. [Komponen](08-components.md) -- separuh penanda dan separuh Python, `navml build`, mixin
9. [Kotak dialog dan kawalan](09-dialogs-and-controls.md) -- membina kotak dialog, menjalankannya, membaca jawapannya
10. [Tetingkap dan menu](10-windows-and-menus.md) -- desktop, tetingkap, bar menu, menu konteks
11. [Widget dari Python](11-widgets-from-python.md) -- mencipta, mengubah, mengikat, membuang dan menutup dalam
    kod
12. [Pangkalan data](12-database.md) -- model, pertanyaan dan dokumen model
13. [Terjemahan dan teks kanan-ke-kiri](13-i18n.md) -- `tr`, katalog, melukis teks dengan cara yang selamat untuk
    bidi

[Galeri widget](widgets/README.md) mempunyai satu halaman untuk setiap widget kongsi: sebuah gambar, penandanya, yang
sama dalam Python, sifat-sifat dan kekuncinya.

## Navigator: pengurus fail

14. [Di dalam Navigator](14-navigator-app.md) -- aplikasi, panel, arahan, tetapan, operasi fail, pemacu
15. [Menulis pemalam](15-plugins.md) -- pemalam daripada `plugin.toml` hingga arahan yang didaftarkan
16. [Pengujian](16-testing.md) -- menjalankan aplikasi tanpa skrin (headless) dan membuat penegasan padanya
17. [Memperluas editor dan pemapar](17-editor-extensions.md) -- sambungan editor dan tandanya, arahan pada editor,
    anak tetingkap di sebelah teks, memaparkan seperti F3
