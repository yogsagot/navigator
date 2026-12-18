# Kubernetes

Pemalam Kubernetes membuka fail di dalam bekas pod anda dalam panel, sama seperti Navigator membuka fail bekas Docker: semak imbas, papar dan sunting fail itu, dan salin fail masuk dan keluar dengan `F5`. Ia juga membuka shell dalam bekas. Ia menjalankan `kubectl` untuk setiap langkah, jadi `kubectl` mesti dipasang dan disediakan untuk kluster anda (`kubectl get pods` berfungsi).

## Membuka pod

`Utiliti > Pautan > Pod Kubernetes...` (atau *Pod Kubernetes...* di bawah *Pautan* dalam senarai `Alt+F1`/`Alt+F2`) membuka pengurus pautan. Di bawah pautan yang anda simpan, ia menyenaraikan setiap bekas yang sedang berjalan dalam pod context semasa, sebagai `namespace/pod/container`; pilih satu dan *Sambungkan*. `Ctrl+R` membaca senarai itu semula. *Baharu* menyimpan yang dipilih sebagai pautan tersimpan.

Dari baris arahan: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, atau `nav k8s:///default/` untuk namespace `default` bagi context semasa.

## Apa yang dipaparkan

Tiga aras pertama ialah milik kluster:

| Di mana | Apa yang disenaraikan |
|---|---|
| Akar | Namespace bagi context |
| Namespace | Pod di dalamnya, setiap satu dengan masa ia bermula. Pod yang tidak berjalan turut disenaraikan, dan memasukinya menyatakan sebabnya |
| Pod | Bekas di dalamnya |
| Bekas | Failnya, dari `/` |

Di dalam bekas, semuanya berfungsi seperti dalam bekas Docker: memapar, menyunting, menyalin masuk dan keluar, membuat direktori, menamakan semula, memadam, atribut, pautan. Namespace, pod dan bekas itu sendiri tidak boleh diubah dari sini, dan fail tidak boleh dialihkan dari satu bekas ke bekas lain dalam satu langkah (sebaliknya ia disalin dan yang asal dipadam).

Bekas memerlukan shell (`sh`) dan alat biasa (`ls`, `stat`, `cat`) supaya failnya dapat dibaca. Bekas distroless (hanya aplikasi, tanpa distribusi) tidak mempunyai satu pun, dan Navigator menyatakannya.

## Shell dalam bekas

`Utiliti > Shell jauh > Pod Kubernetes...` memilih bekas dalam pengurus pautan yang sama dan membuka shell di sana (`kubectl exec -it`), dalam direktori yang dipilih, dengan `bash` apabila bekas itu memilikinya. Tetingkap ditutup apabila anda keluar dari shell; ia kekal terbuka apabila `kubectl` itu sendiri gagal, supaya anda boleh membaca sebabnya.

## Context

Context ialah hos alamat: `k8s://prod/...` menggunakan context `prod` bagi `kubectl`, dan yang kosong (`k8s:///...`) menggunakan context semasa. Nama context yang mengandungi titik bertindih atau garis miring, seperti nama kluster EKS, ditulis dalam bentuk terkod dalam alamat.
