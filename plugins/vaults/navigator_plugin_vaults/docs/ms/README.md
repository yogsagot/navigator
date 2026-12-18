# Peti besi

Pemalam vaults membuka peti besi yang disulitkan dalam panel: anda memberikan kata laluan, dan panel menunjukkan fail di
dalamnya, dinyahsulit, untuk digunakan seperti mana-mana direktori. Mengunci peti besi menutupnya semula.

| Jenis | Apakah peti besi | Keperluan |
|---|---|---|
| gocryptfs | Direktori yang mengandungi `gocryptfs.conf` | `gocryptfs` dan FUSE |
| CryFS | Direktori yang mengandungi `cryfs.config` | `cryfs` dan FUSE |
| VeraCrypt | Fail volum, `.hc` (atau `.tc` TrueCrypt) | `veracrypt`, dan kebenaran untuk melekap (ia memintanya melalui sudo) |

Jenis yang programnya tidak dipasang menyatakan apa yang perlu dipasang.

## Membuka

- `Enter` pada `gocryptfs.conf` atau `cryfs.config` sesuatu peti besi, atau pada volum VeraCrypt.
- `Cakera > Pemalam > Peti besi disulitkan > Buka peti besi...`: peti besi di bawah kursor, atau direktori peti besi
  tempat panel berada.
- *Buka peti besi...* dalam menu klik kanan (di bawah *Pemalam*) sesuatu peti besi.

Kata laluan diminta dalam kotak dialog (sekali lagi, jika salah) dan diserahkan kepada alat secara peribadi: ia tidak
pernah muncul pada baris arahan yang boleh dilihat oleh pengguna lain. Peti besi dibuka dalam direktori peribadi milik
Navigator, dan panel pergi ke sana. Peti besi yang terbuka disenaraikan dalam kotak `Alt+F1`/`Alt+F2`.

## Mengunci

`Cakera > Pemalam > Peti besi disulitkan > Kunci peti besi` mengunci peti besi tempat panel berada (atau bertanya yang
mana, apabila beberapa terbuka), dan *Kunci semua* mengunci kesemuanya. Setiap panel di dalamnya terlebih dahulu kembali
ke direktori tempat peti besi itu terletak, supaya tiada apa-apa yang menahannya terbuka; peti besi yang masih sibuk
seketika dicuba semula.

Apabila Navigator keluar, peti besi yang dibukanya dikunci. Peti besi yang dibiarkan terbuka oleh sesi yang tidak
berakhir secara biasa dikemas pada permulaan seterusnya.

## Tetapan

Dalam `navigator.ini`, di bawah `[plugin_vaults]`:

| Tetapan | Apa yang dilakukannya |
|---|---|
| `enter_opens_vault` | `Enter` pada fail konfigurasi atau volum sesuatu peti besi membuka peti besi itu (hidup pada mulanya); dimatikan, `Enter` membukanya seperti mana-mana fail |
| `lock_on_exit` | Mengunci peti besi yang terbuka apabila Navigator keluar (hidup pada mulanya) |
