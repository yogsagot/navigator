# Kubernetes

Plugin Kubernetes membuka berkas di dalam kontainer pod Anda di sebuah panel, sama seperti Navigator membuka berkas
kontainer Docker: jelajahi, tampilkan, dan sunting berkas itu, serta salin berkas masuk dan keluar dengan `F5`. Plugin
ini juga membuka shell di dalam kontainer. Plugin ini menjalankan `kubectl` untuk setiap langkah, jadi `kubectl` harus
terpasang dan disiapkan untuk cluster Anda (`kubectl get pods` berfungsi).

## Membuka pod

`Utilitas > Tautan > Pod Kubernetes...` (atau *Pod Kubernetes...* di bawah *Tautan* dalam daftar `Alt+F1`/`Alt+F2`)
membuka pengelola tautan. Di bawah tautan Anda yang tersimpan, pengelola itu menampilkan setiap kontainer yang sedang
berjalan di pod context saat ini, sebagai `namespace/pod/container`; pilih salah satu lalu tekan *Sambungkan*.
`Ctrl+R` membaca daftar itu lagi. *Baru* menyimpan yang dipilih sebagai tautan tersimpan.

Dari baris perintah: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, atau `nav k8s:///default/` untuk namespace
`default` milik context saat ini.

## Apa yang ditampilkan

Tiga tingkat pertama adalah milik cluster:

| Di mana | Apa yang dicantumkan |
|---|---|
| Akar | Namespace milik context |
| Sebuah namespace | Pod-nya, masing-masing dengan waktu mulainya. Pod yang tidak berjalan tetap dicantumkan, dan memasukinya memberi tahu alasannya |
| Sebuah pod | Kontainernya |
| Sebuah kontainer | Berkasnya, mulai dari `/` |

Di dalam kontainer semuanya berfungsi seperti di kontainer Docker: menampilkan, menyunting, menyalin masuk dan keluar,
membuat direktori, mengganti nama, menghapus, atribut, tautan. Namespace, pod, dan kontainer itu sendiri tidak dapat
diubah dari sini, dan berkas tidak dapat dipindahkan dari satu kontainer ke kontainer lain dalam satu langkah (berkas
disalin lalu aslinya dihapus).

Kontainer memerlukan shell (`sh`) dan alat yang biasa (`ls`, `stat`, `cat`) agar berkasnya dapat dibaca. Kontainer
distroless (tanpa distribusi) tidak memiliki satu pun, dan Navigator memberitahukannya.

## Shell di dalam kontainer

`Utilitas > Shell jarak jauh > Pod Kubernetes...` memilih kontainer di pengelola tautan yang sama dan membuka shell di
sana (`kubectl exec -it`), di direktori yang dipilih, dengan `bash` bila kontainer memilikinya. Jendela tertutup saat
Anda keluar dari shell; jendela tetap terbuka bila `kubectl` sendiri gagal, agar Anda dapat membaca alasannya.

## Context

Context adalah host dari alamat: `k8s://prod/...` memakai context `prod` milik `kubectl`, dan host kosong
(`k8s:///...`) memakai context saat ini. Nama context yang berisi titik dua atau garis miring, seperti nama cluster
EKS, ditulis dalam bentuk tersandi di alamat.
