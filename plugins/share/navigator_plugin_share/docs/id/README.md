# Berbagi web

Plugin berbagi web mengirim berkas ke ponsel, tablet, atau komputer lain di jaringan yang sama, tanpa kabel, cloud,
atau aplikasi: Navigator menawarkan berkas di halaman web sementara, dan perangkat lain membukanya dengan memindai kode
QR.

## Berbagi

Pilih berkas (dan direktori) lalu pilih `Utilitas > Plugin > Berbagi via web...`, atau *Bagikan di jaringan...* di menu
klik kanan (di bawah *Plugin*). Sebuah jendela terbuka dengan:

- kode QR: pindai dengan kamera ponsel untuk membuka halaman;
- alamat, untuk diketik di peramban komputer lain (*Salin alamat* menaruhnya di papan klip);
- berapa kali sesuatu telah diunduh, di judul dan di samping alamat.

Halaman itu mencantumkan apa yang dibagikan: setiap berkas untuk diunduh, setiap direktori sebagai zip berisi isinya,
dan, bila lebih dari satu, semuanya sebagai satu zip. Tutup jendela, atau tekan *Hentikan berbagi*, untuk mengakhiri
berbagi; berbagi juga berakhir saat Navigator keluar. Anda dapat terus bekerja di Navigator selama berbagi berlangsung.

## Yang perlu diketahui tentang keamanan

- Alamat memuat kode acak. Perangkat tanpa kode itu (atau dengan kode yang salah) mendapat *not found*, dan tidak ada
  hal lain yang pernah ditawarkan: hanya yang Anda pilih, tidak pernah berkas lain di komputer. Tautan di dalam
  direktori yang dibagikan yang mengarah ke luar direktori itu tidak dimasukkan ke zip-nya.
- Berbagi hanya ada di jaringan lokal, dan hanya berlangsung selama jendelanya terbuka.
- Halaman itu HTTP biasa, bukan HTTPS: siapa pun di jaringan yang sama yang melihat alamatnya dapat mengambil berkas.
  Gunakan di jaringan yang Anda percayai (di rumah, bukan Wi-Fi kafe).
- Firewall di komputer ini dapat menghalangi perangkat lain: izinkan port yang ditampilkan di alamat, atau tetapkan
  port tetap (lihat di bawah) dan izinkan port itu.

## Menerima berkas

Bila `allow_upload` hidup, halaman juga memiliki *Send files here* (kirim berkas ke sini): berkas yang dikirim dari
ponsel masuk ke direktori panel, dengan namanya sendiri (diberi nomor bila nama sudah dipakai), masing-masing tidak
lebih besar dari batasnya. Mati pada awalnya.

## Pengaturan

Di `navigator.ini`, di bawah `[plugin_share]`:

| Pengaturan | Fungsinya |
|---|---|
| `allow_upload` | Halaman menerima berkas yang dikirim kepadanya (mati pada awalnya) |
| `max_upload_mib` | Berkas terbesar yang dapat dikirim, dalam MiB (2048) |
| `address` | Alamat tempat berbagi; bila kosong, alamat komputer ini di jaringan lokal |
| `port` | Port; 0 (pada awalnya): port bebas mana pun |

Kode QR memerlukan paket Python `segno`; tanpanya jendela hanya menampilkan alamat.
