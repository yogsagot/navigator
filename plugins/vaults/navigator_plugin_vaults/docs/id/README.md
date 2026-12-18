# Brankas

Plugin brankas membuka brankas terenkripsi di sebuah panel: Anda memberikan kata sandi, dan panel menampilkan berkas di
dalamnya, sudah didekripsi, untuk dikerjakan seperti direktori mana pun. Mengunci brankas menutupnya kembali.

| Jenis | Apa itu brankas | Yang diperlukan |
|---|---|---|
| gocryptfs | Direktori yang memuat `gocryptfs.conf` | `gocryptfs` dan FUSE |
| CryFS | Direktori yang memuat `cryfs.config` | `cryfs` dan FUSE |
| VeraCrypt | Berkas volume, `.hc` (atau `.tc` milik TrueCrypt) | `veracrypt`, dan izin untuk memasang (izin itu diminta melalui sudo) |

Jenis yang programnya belum terpasang memberi tahu apa yang perlu dipasang.

## Membuka

- `Enter` pada `gocryptfs.conf` atau `cryfs.config` sebuah brankas, atau pada volume VeraCrypt.
- `Disk > Plugin > Brankas terenkripsi > Buka brankas...`: brankas di bawah kursor, atau direktori brankas tempat panel
  berada.
- *Buka brankas...* di menu klik kanan sebuah brankas (di bawah *Plugin*).

Kata sandi ditanyakan dalam sebuah kotak (lagi, jika salah) dan diserahkan ke alatnya secara privat: kata sandi tidak
pernah muncul di baris perintah yang dapat dilihat pengguna lain. Brankas dibuka di direktori privat milik Navigator,
dan panel pindah ke sana. Brankas yang terbuka tercantum di daftar `Alt+F1`/`Alt+F2`.

## Mengunci

`Disk > Plugin > Brankas terenkripsi > Kunci brankas` mengunci brankas tempat panel berada (atau bertanya yang mana,
bila beberapa terbuka), dan *Kunci semua* mengunci semuanya. Setiap panel di dalamnya lebih dulu kembali ke direktori
tempat brankas itu berada, sehingga tidak ada yang menahannya tetap terbuka; brankas yang masih sibuk sesaat dicoba
lagi.

Saat Navigator keluar, brankas yang dibukanya dikunci. Brankas yang dibiarkan terbuka oleh sesi yang tidak berakhir
dengan normal dirapikan pada awal berikutnya.

## Pengaturan

Di `navigator.ini`, di bawah `[plugin_vaults]`:

| Pengaturan | Fungsinya |
|---|---|
| `enter_opens_vault` | `Enter` pada berkas konfigurasi atau volume sebuah brankas membuka brankas itu (hidup pada awalnya); bila mati, `Enter` membukanya seperti berkas biasa |
| `lock_on_exit` | Mengunci brankas yang terbuka saat Navigator keluar (hidup pada awalnya) |
