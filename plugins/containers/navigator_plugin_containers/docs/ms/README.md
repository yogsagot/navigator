# Bekas dan Android

Pemalam Bekas dan Android membuka fail di dalam bekas Docker atau Podman yang sedang berjalan, atau pada telefon atau tablet Android, dalam panel: semak imbas, papar dan sunting fail itu, dan salin fail masuk dan keluar dengan `F5`. Ia juga membuka shell di sana. Setiap langkah menjalankan arahan: `docker exec`, `podman exec` atau `adb shell`, jadi arahan itu mesti dipasang. Entri yang arahannya tiada dikelabukan, dan petua alatnya menyatakan apa yang perlu dipasang.

## Membuka bekas atau peranti

`Utiliti > Pautan > Bekas Docker...`, *Bekas Podman...* atau *Peranti Android (adb)...* (juga di bawah *Pautan* dalam senarai `Alt+F1`/`Alt+F2`) membuka pengurus pautan seperti protokol yang lain. Di bawah pautan yang anda simpan, ia menyenaraikan apa yang ada sekarang: bekas yang sedang berjalan dengan imejnya, atau peranti yang disambungkan dengan modelnya. Pilih satu dan *Sambungkan*. `Ctrl+R` membaca senarai itu semula, dan *Baharu* menyimpan yang dipilih sebagai pautan tersimpan.

| Baris | Apakah ia |
|---|---|
| *Bekas* | Nama atau ID bekas |
| *Pengguna* | Sebagai siapa arahan dijalankan di dalam bekas (`exec -u`). Kosong bermaksud pengguna bekas itu sendiri |
| *No. siri* | Nombor siri peranti, seperti yang disenaraikan oleh `adb devices`. Peranti pada rangkaian turut mempunyai portnya |
| *Direktori* | Tempat panel bermula. Kosong bermaksud direktori kerja bekas, atau `/sdcard` pada peranti |

Dari baris arahan: `nav docker://web/srv`, `nav podman://box/` atau `nav adb://R58M123ABC/sdcard/DCIM`.

Peranti mesti menghidupkan penyahpepijatan USB dan membenarkannya untuk komputer ini. Peranti yang belum membenarkannya disenaraikan sebagai *unauthorized*; benarkannya pada peranti, kemudian cuba lagi.

## Apa yang berfungsi

Memapar, menyunting, menyalin masuk dan keluar, membuat direktori, menamakan semula, memadam, atribut dan pautan semuanya berfungsi, seperti pada pelayan. Bekas memerlukan shell (`sh`) dan alat biasa (`ls`, `stat`, `cat`) supaya failnya dapat dibaca; bekas yang dibina tanpanya tidak boleh dibuka, dan Navigator menyatakannya. Bekas yang berhenti semasa ia dipaparkan menutup sambungan, dan panel kembali ke cakera.

## Shell di sana

`Utiliti > Shell jauh > Bekas Docker...`, *Bekas Podman...* atau *Peranti Android (adb)...* memilih tempat dalam pengurus pautan yang sama dan membuka shell di sana dalam tetingkap: `docker exec -it` dengan shell log masuk pengguna, atau `adb shell`, dalam direktori yang dipilih. Tetingkap ditutup apabila shell tamat, dan kekal apabila arahan itu sendiri gagal, supaya anda boleh membaca sebabnya.
