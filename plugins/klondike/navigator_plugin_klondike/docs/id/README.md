# Solitaire Klondike

Permainan kartu solitaire untuk satu pemain. Pilih `≡ > Permainan > Solitaire Klondike`.

## Aturan

Dek dibagi ke dalam tujuh kolom, dengan kartu terakhir di setiap kolom terbuka; sisanya adalah stok, di kiri atas.
Pindahkan ke-52 kartu ke empat fondasi di kanan atas: masing-masing dimulai dengan As dan disusun naik dalam satu
jenis sampai King.

- Di kolom, sebuah kartu diletakkan di atas kartu yang satu tingkat lebih tinggi dan berwarna lain (7 merah di atas 8
  hitam). Deretan yang disusun seperti itu berpindah bersama-sama.
- Kolom kosong hanya menerima King (beserta apa pun yang sudah disusun di atasnya).
- Ketika kartu-kartu terbuka di sebuah kolom dipindahkan, kartu di bawahnya ikut terbuka.
- Stok membagikan kartu ke tumpukan buangan di sebelahnya, satu per satu atau tiga sekaligus (lihat Atur); hanya
  kartu teratas tumpukan buangan yang bisa dimainkan. Ketika stok habis, stok mengambil kembali tumpukan buangan dan
  membagikannya lagi.

## Bermain

Dengan tetikus: klik sebuah kartu untuk mengangkatnya, bersama kartu-kartu di atasnya; klik sebuah tumpukan untuk
meletakkannya di sana. Klik pada stok mengambil kartu. Klik ganda mengirim kartu ke fondasinya.

| Tombol | Fungsinya |
|---|---|
| `Left`, `Right` | Memindahkan kursor dari tumpukan ke tumpukan |
| `1`–`7` | Pergi ke kolom itu |
| `Up`, `Down` | Di kolom, kartu yang akan diangkat (dan bersamanya kartu-kartu di bawahnya) |
| `Enter` | Mengangkat, atau meletakkan di tumpukan tempat kursor berada |
| `Esc` | Mengembalikan yang sudah diangkat (jika tidak ada yang diangkat: menutup jendela) |
| `Space` | Mengambil dari stok |
| `F`, `Ins` | Mengirim kartu di kursor ke fondasinya |
| `Ctrl+Z`, `Alt+Backspace` | Urungkan |
| `F3` | Mainkan sisanya: begitu semua kartu terbuka, semua yang tersisa naik dengan sendirinya |
| `F2` | Bagi baru |
| `F4` | Rekor |
| `F5` | Atur |

Yang Anda angkat ditampilkan dengan warna kuning. Kartu-kartu tertutup di sebuah kolom dilipat menjadi satu kartu
dengan jumlahnya tertulis di atasnya. Jumlah langkah dan waktu ditampilkan di atas meja; jam mulai berjalan pada
langkah pertama Anda dan berhenti selama Anda berada di jendela lain.

## Rekor

Untuk setiap cara mengambil kartu: jumlah pembagian yang dimainkan dan dimenangkan, kemenangan tercepat, dan
kemenangan dengan langkah paling sedikit. Sebuah pembagian dihitung sebagai dimainkan begitu Anda membuat satu langkah
di dalamnya.

## Atur

Mengambil satu kartu sekali ambil, atau tiga (lebih sulit). OK membagi ulang. Pilihan ini disimpan di
`navigator.ini` sebagai `draw` di bawah `[plugin_klondike]`.
