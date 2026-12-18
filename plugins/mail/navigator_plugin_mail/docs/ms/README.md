# Mel

Pemalam mail membuka fail mel seperti Navigator membuka zip: `Enter` pada `.eml` (satu mesej) atau `.mbox` (peti mel
yang berisi banyak mesej) masuk ke dalamnya. Lihat apa yang ada di dalam dengan `F3`, dan salin lampiran keluar ke
panel yang satu lagi dengan `F5`. Tiada apa-apa di dalamnya boleh diubah.

## Apa yang ada di dalam

`.mbox` mengandungi satu direktori bagi setiap mesej, bernombor mengikut urutan mesej dalam fail, dengan tarikh dan
subjeknya: `12 2026-12-01 Invois untuk November`. `.eml` mengandungi fail yang sama secara terus.

| Fail | Apakah ia |
|---|---|
| `message.txt` | Daripada siapa dan kepada siapa, tarikh dan subjek, kemudian teks mesej |
| `message.html` | Versi HTML mesej, jika ada (`F3` memaparkannya dalam bentuk tersusun) |
| `message.eml` | Mesej sebagaimana ia dalam fail, lengkap dengan semua pengepalanya |
| Setiap lampiran | Di bawah namanya sendiri. Dua lampiran dengan nama yang sama dinomborkan (`data (2).csv`); lampiran tanpa nama dinamakan `attachment-N` |
| Mesej yang dimajukan | Sebagai `Subject.eml`, yang pula dimasuki oleh `Enter` |

## Fail mel lain

Fail mel tanpa salah satu sambungan ini (`Inbox` Thunderbird, satu fail daripada Maildir) dibuka dengan `Ctrl+PgDn`
(`Fail > Arkib > Buka arkib`) padanya.

Peti mel yang besar dibaca sekali semasa dibuka, di bawah kotak yang boleh dihentikan dengan `Esc`.

## Tetapan

`[plugin_mail] enter_opens_mail` dalam `navigator.ini` (hidup pada mulanya): jika dimatikan, `Enter` pada `.eml` atau
`.mbox` membukanya seperti fail lain, dalam program mel anda; `Ctrl+PgDn` masih masuk ke dalamnya. Ia berkuat kuasa
pada permulaan seterusnya.
