# Kontainer dan Android

Plugin Kontainer dan Android membuka berkas di dalam kontainer Docker atau Podman yang sedang berjalan, atau di ponsel atau tablet Android, di sebuah panel: jelajahi, tampilkan, dan sunting berkas itu, serta salin berkas masuk dan keluar dengan `F5`. Plugin ini juga membuka shell di sana. Setiap langkah menjalankan perintah: `docker exec`, `podman exec` atau `adb shell`, jadi perintah itu harus terpasang. Entri yang perintahnya tidak ada ditampilkan kelabu, dan keterangan alatnya memberi tahu apa yang perlu dipasang.

## Membuka kontainer atau perangkat

`Utilitas > Tautan > Kontainer Docker...`, *Kontainer Podman...* atau *Perangkat Android (adb)...* (juga di bawah *Tautan* dalam daftar `Alt+F1`/`Alt+F2`) membuka pengelola tautan seperti milik protokol lainnya. Di bawah tautan Anda yang tersimpan, pengelola itu menampilkan apa yang ada di sana sekarang: kontainer yang sedang berjalan beserta image-nya, atau perangkat yang terpasang beserta modelnya. Pilih salah satu lalu tekan *Sambungkan*. `Ctrl+R` membaca daftar itu lagi, dan *Baru* menyimpan yang dipilih sebagai tautan tersimpan.

| Baris | Apa itu |
|---|---|
| *Kontainer* | Nama atau ID kontainer |
| *Pengguna* | Sebagai siapa perintah dijalankan di dalam kontainer (`exec -u`). Kosong berarti pengguna kontainer itu sendiri |
| *Nomor seri* | Nomor seri perangkat, seperti yang dicantumkan `adb devices`. Perangkat di jaringan juga menyertakan port-nya |
| *Direktori* | Tempat panel dimulai. Kosong berarti direktori kerja kontainer, atau `/sdcard` di perangkat |

Dari baris perintah: `nav docker://web/srv`, `nav podman://box/` atau `nav adb://R58M123ABC/sdcard/DCIM`.

Perangkat harus mengaktifkan debugging USB dan mengizinkannya untuk komputer ini. Perangkat yang belum mengizinkannya ditampilkan sebagai *unauthorized*; izinkan di perangkat, lalu coba lagi.

## Apa yang berfungsi

Menampilkan, menyunting, menyalin masuk dan keluar, membuat direktori, mengganti nama, menghapus, atribut, dan tautan semuanya berfungsi, seperti di server. Kontainer memerlukan shell (`sh`) dan alat yang biasa (`ls`, `stat`, `cat`) agar berkasnya dapat dibaca; kontainer yang dibangun tanpa itu tidak dapat dibuka, dan Navigator memberitahukannya. Kontainer yang berhenti selagi ditampilkan menutup koneksi, dan panel kembali ke disk.

## Shell di sana

`Utilitas > Shell jarak jauh > Kontainer Docker...`, *Kontainer Podman...* atau *Perangkat Android (adb)...* memilih tempat di pengelola tautan yang sama dan membuka shell di sana dalam sebuah jendela: `docker exec -it` dengan shell login pengguna, atau `adb shell`, di direktori yang dipilih. Jendela tertutup saat shell berakhir, dan tetap terbuka bila perintah itu sendiri gagal, agar Anda dapat membaca alasannya.
