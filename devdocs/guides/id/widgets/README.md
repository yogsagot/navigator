<!-- source: 89d12b181222 -->
# Galeri widget

Setiap widget yang dibagi bersama oleh navkit dan navml, masing-masing satu halaman: tampilannya, cara
mendeklarasikannya dalam `.nml`, cara membangunnya dalam Python, serta properti, peristiwa dan tombolnya. Gambarnya
digambar dari contoh Python halaman itu sendiri, dalam tema bawaan Navigator, oleh `tools/widget_shots.py`.

Bacalah [Kotak dialog dan kontrol](../09-dialogs-and-controls.md) dan [Widget dari Python](../11-widgets-from-python.md)
terlebih dahulu untuk memahami bagaimana semua ini saling terkait.

## Teks dan tombol

- [StaticText](static-text.md) -- teks yang tidak pernah mendapat fokus, dibungkus (wrap) atau tidak
- [Label](label.md) -- keterangan yang huruf bertandanya memindahkan fokus ke kontrol lain
- [Button](button.md) -- tombol tekan: sebuah perintah, atau klik yang ditangani
- [ButtonRow](button-row.md) -- tombol-tombol milik kotak dialog sendiri, di tengah dalam satu baris

## Masukan

- [InputLine](input-line.md) -- satu baris teks yang dapat disunting
- [Field](field.md) -- keterangan, baris masukan dan tombol riwayat dalam satu baris
- [MaskedLine](masked-line.md) -- baris yang hanya menerima apa yang diizinkan maskernya
- [MaskedField](masked-field.md) -- baris bermasker dengan keterangannya
- [HexLine](hex-line.md) -- byte yang diketik dalam heksadesimal

## Pilihan

- [CheckBoxes](check-boxes.md) -- beberapa sakelar hidup/mati, satu nilai berupa bit
- [RadioButtons](radio-buttons.md) -- satu pilihan dari beberapa
- [ChoiceLine](choice-line.md) -- satu pilihan dari beberapa, ditampilkan dalam satu baris
- [ChoiceField](choice-field.md) -- baris pilihan dengan keterangannya
- [DropDown](drop-down.md) -- daftar yang turun di bawah sebuah baris
- [ColorSelector](color-selector.md) -- warna latar depan dan latar belakang yang dipilih dari enam belas warna

## Daftar dan pohon

- [ListViewer](list-viewer.md) -- daftar bergulir dengan kursor
- [TreeView](tree-view.md) -- pohon yang membuka dan menutup cabang-cabangnya
- [HistoryList](history-list.md) -- baris-baris yang diketik sebelumnya, dan `History` di baliknya
- [FileList](file-list.md) -- berkas-berkas sebuah direktori, untuk kotak dialog berkas
- [FileDialog](file-dialog.md) -- membuka atau menyimpan berkas

## Tanggal dan waktu

- [DateField](date-field.md) -- tanggal yang diketik per bagian, dengan tombol kalender
- [DateButton](date-button.md) -- tombol yang menurunkan kalender, dan `Calendar` di dalamnya
- [TimeField](time-field.md) -- waktu yang diketik per bagian, dengan tombol pemilih
- [TimeButton](time-button.md) -- tombol yang menurunkan pemilih waktu

## Kotak dialog dan pengelompokan

- [Modal](modal.md) -- kotak berbingkai yang mengambil papan ketik sampai ditutup
- [Dialog](dialog.md) -- modal dengan sebaris tombol dan sebuah jawaban
- [GroupBox](group-box.md) -- bingkai berketerangan di sekeliling kontrol-kontrol yang berkaitan
- [ScrollBar](scroll-bar.md) -- bilah dengan panah dan penggeser
- [TabView](tab-view.md) -- halaman-halaman di balik tab, dan `TabPage` yang merupakan salah satunya
- [TabStrip](tab-strip.md) -- sebaris tab tersendiri

## Tata letak

- [HorizontalLayout](horizontal-layout.md) -- anak-anak berdampingan
- [VerticalLayout](vertical-layout.md) -- anak-anak satu di bawah yang lain
- [GridLayout](grid-layout.md) -- anak-anak dalam baris dan kolom
- [DockLayout](dock-layout.md) -- anak-anak yang ditambatkan ke tepi, satu mengisi sisanya
- [StackLayout](stack-layout.md) -- anak-anak bertumpuk satu di atas yang lain, satu yang ditampilkan
- [Spacer](spacer.md) -- ruang kosong yang direntangkan oleh tata letak

## Jendela

- [Desktop](desktop.md) -- lapisan tempat jendela-jendela berada
- [Window](window.md) -- jendela berbingkai yang dapat dipindah, diubah ukurannya dan diperbesar
- [WindowList](window-list.md) -- jendela-jendela yang terbuka sebagai daftar
- [WindowStrip](window-strip.md) -- jendela-jendela yang terbuka sebagai sebaris tab
- [WindowManagerDialog](window-manager-dialog.md) -- kotak dialog yang mendaftar, berpindah antara dan menutup jendela

## Menu

- [MenuBar](menu-bar.md) -- baris menu, dengan `SubMenu`, `MenuItem` dan `MenuLine`
- [MenuBox](menu-box.md) -- kotak yang diturunkan oleh menu
- [PopupMenu](popup-menu.md) -- menu yang ditampilkan di mana saja dan menjawab dengan item yang dipilih
- [ContextMenu](context-menu.md) -- menu klik kanan

## Umpan balik dan waktu

- [ProgressBar](progress-bar.md) -- seberapa banyak suatu pekerjaan sudah selesai
- [Spinner](spinner.md) -- pekerjaan yang sedang berjalan, yang lamanya tidak diketahui
- [Toast](toast.md) -- pesan singkat yang hilang dengan sendirinya
- [Timer](timer.md) -- detak setiap selang waktu tertentu, dideklarasikan dalam markup
- [OptionStrip](option-strip.md) -- sakelar di sepanjang tepi bingkai

## Membuat sendiri

- [Control](control.md) -- dasar setiap kontrol yang dapat dicapai papan ketik kotak dialog
- [Cluster](cluster.md) -- dasar kotak centang dan tombol radio
- [Widget](widget.md) -- dasar navkit untuk segala sesuatu di layar
- [Tooltip](tooltip.md) -- petunjuk yang ditampilkan di atas sebuah widget
