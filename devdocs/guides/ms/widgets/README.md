<!-- source: 89d12b181222 -->
# Galeri widget

Setiap widget yang dikongsi oleh navkit dan navml, satu halaman setiap satu: rupanya, cara mengisytiharkannya dalam
`.nml`, cara membinanya dalam Python, serta sifat, peristiwa dan kekuncinya. Gambar-gambarnya dilukis daripada contoh
Python halaman itu sendiri, dalam tema lalai Navigator, oleh `tools/widget_shots.py`.

Baca [Kotak dialog dan kawalan](../09-dialogs-and-controls.md) dan [Widget dari Python](../11-widgets-from-python.md)
dahulu untuk memahami cara semua ini bergabung.

## Teks dan butang

- [StaticText](static-text.md) -- teks yang tidak pernah menerima fokus, dibalut atau tidak
- [Label](label.md) -- kapsyen yang huruf bertandanya memberi fokus kepada kawalan lain
- [Button](button.md) -- butang tekan: satu arahan, atau satu klik untuk dikendalikan
- [ButtonRow](button-row.md) -- butang-butang kotak dialog itu sendiri, di tengah dalam satu baris

## Input

- [InputLine](input-line.md) -- satu baris teks yang boleh disunting
- [Field](field.md) -- kapsyen, baris input dan butang sejarah dalam satu baris
- [MaskedLine](masked-line.md) -- baris yang menerima hanya apa yang dibenarkan oleh topengnya
- [MaskedField](masked-field.md) -- baris bertopeng bersama kapsyennya
- [HexLine](hex-line.md) -- bait yang ditaip dalam heksadesimal

## Pilihan

- [CheckBoxes](check-boxes.md) -- beberapa suis hidup/mati, satu nilai bit
- [RadioButtons](radio-buttons.md) -- satu pilihan daripada beberapa
- [ChoiceLine](choice-line.md) -- satu pilihan daripada beberapa, dipaparkan pada satu baris
- [ChoiceField](choice-field.md) -- baris pilihan bersama kapsyennya
- [DropDown](drop-down.md) -- senarai yang melungsur di bawah sebuah baris
- [ColorSelector](color-selector.md) -- warna latar depan dan latar belakang yang dipilih daripada enam belas warna

## Senarai dan pepohon

- [ListViewer](list-viewer.md) -- senarai yang menatal dengan kursor
- [TreeView](tree-view.md) -- pepohon yang membuka dan menutup cabangnya
- [HistoryList](history-list.md) -- baris-baris yang ditaip sebelum ini, dan `History` di sebaliknya
- [FileList](file-list.md) -- fail-fail sebuah direktori, untuk kotak dialog fail
- [FileDialog](file-dialog.md) -- membuka atau menyimpan fail

## Tarikh dan masa

- [DateField](date-field.md) -- tarikh yang ditaip mengikut bahagiannya, dengan butang kalendar
- [DateButton](date-button.md) -- butang yang melungsurkan kalendar, dan `Calendar` di dalamnya
- [TimeField](time-field.md) -- masa yang ditaip mengikut bahagiannya, dengan butang pemilih
- [TimeButton](time-button.md) -- butang yang melungsurkan pemilih masa

## Kotak dialog dan pengumpulan

- [Modal](modal.md) -- kotak berbingkai yang memegang papan kekunci sehingga ia ditutup
- [Dialog](dialog.md) -- modal dengan sebaris butang dan satu jawapan
- [GroupBox](group-box.md) -- bingkai berkapsyen di sekeliling kawalan yang berkaitan
- [ScrollBar](scroll-bar.md) -- bar dengan anak panah dan ibu jari
- [TabView](tab-view.md) -- halaman di sebalik tab, dan `TabPage` yang merupakan satu halaman
- [TabStrip](tab-strip.md) -- sebaris tab yang berdiri sendiri

## Susun atur

- [HorizontalLayout](horizontal-layout.md) -- anak-anak bersebelahan
- [VerticalLayout](vertical-layout.md) -- anak-anak satu di bawah yang lain
- [GridLayout](grid-layout.md) -- anak-anak dalam baris dan lajur
- [DockLayout](dock-layout.md) -- anak-anak dilabuhkan ke tepi, satu mengisi selebihnya
- [StackLayout](stack-layout.md) -- anak-anak bertindan, satu dipaparkan
- [Spacer](spacer.md) -- ruang kosong yang diregangkan oleh susun atur

## Tetingkap

- [Desktop](desktop.md) -- lapisan tempat tetingkap berada
- [Window](window.md) -- tetingkap berbingkai yang boleh dialihkan, diubah saiz dan dizum
- [WindowList](window-list.md) -- tetingkap yang terbuka sebagai senarai
- [WindowStrip](window-strip.md) -- tetingkap yang terbuka sebagai sebaris tab
- [WindowManagerDialog](window-manager-dialog.md) -- kotak dialog yang menyenaraikan, menukar dan menutup tetingkap

## Menu

- [MenuBar](menu-bar.md) -- baris menu, dengan `SubMenu`, `MenuItem` dan `MenuLine`
- [MenuBox](menu-box.md) -- kotak yang dibuka ke bawah oleh menu
- [PopupMenu](popup-menu.md) -- menu yang dipaparkan di mana-mana dan menjawab item yang dipilih
- [ContextMenu](context-menu.md) -- menu klik kanan

## Maklum balas dan masa

- [ProgressBar](progress-bar.md) -- berapa banyak sesuatu kerja telah selesai
- [Spinner](spinner.md) -- kerja yang sedang berjalan, tanpa diketahui panjangnya
- [Toast](toast.md) -- mesej pendek yang hilang sendiri
- [Timer](timer.md) -- satu detik sekali-sekala, diisytiharkan dalam penanda
- [OptionStrip](option-strip.md) -- suis di sepanjang tepi bingkai

## Membina sendiri

- [Control](control.md) -- asas setiap kawalan yang dicapai oleh papan kekunci kotak dialog
- [Cluster](cluster.md) -- asas kotak semak dan butang radio
- [Widget](widget.md) -- asas navkit bagi segala-galanya pada skrin
- [Tooltip](tooltip.md) -- petunjuk yang dipaparkan di atas widget
