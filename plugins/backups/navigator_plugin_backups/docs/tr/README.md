# Yedekler

backups eklentisi [restic](https://restic.net) ve [BorgBackup](https://www.borgbackup.org) depolarını bir panelde
açar. Bir deponun anlık görüntüleri dizinler olarak listelenir ve her birinin içinde onun kaydettikleri bulunur. `F3`
bir dosyayı o zamanki hâliyle gösterir, `F5` ise dosyaları ve dizinleri diğer panele kopyalar: anlık görüntünün
tamamını geri yüklemeden yalnızca ihtiyacınız olanı geri yükleyebilirsiniz. Buradan bir depodaki hiçbir şey
değiştirilemez.

Eklenti `restic` ya da `borg` komutunu kendisi çalıştırır, bu yüzden kullandığınız kurulu olmalıdır. Eksik bir komut
kendi menü öğesini gri yapar; öğe neyin kurulacağını söyler.

## Bir depoyu açmak

- `Araçlar > Bağlantı > restic deposu...` ya da `borg deposu...`, veya `Alt+F1`/`Alt+F2` kutusunda *Bağlantı*
  altındaki aynı öğeler. Depoyu araca verdiğiniz gibi yazın: `/srv/backup` gibi bir dizin ya da
  `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` veya `ssh://ann@nas/./borg` gibi uzak bir depo.
- Paneldeki bir deponun dizininde, sağ tık menüsünün *Eklentiler > Yedek deposu olarak aç* öğesi.

`Alt+H` (*Bağlantıyı kes*), her bağlantıyı kapattığı gibi onu da kapatır.

## Neler gösterilir

| Nerede | Ne |
|---|---|
| Kök | restic: her anlık görüntü, alındığı zamana ve kısa kimliğine göre adlandırılmış (`2026-12-08_101500_ab12cd34`). borg: her arşiv kendi adıyla |
| Bir anlık görüntünün içinde | Kaydettiği dosyalar ve dizinler, boyutları, zamanları ve izinleriyle; bağlantılar nereyi gösterdiklerini belirtir |

restic her seferinde bir dizini listeler, bu yüzden çok büyük bir anlık görüntü bile hızla açılır. borg bir arşivi
yalnızca bütün olarak listeleyebilir, bu yüzden bir borg arşivine ilk adım, arşivin tüm dosya adlarını okur (bir kez:
liste saklanır). Büyük bir arşiv biraz zaman alabilir.

`F3` önce dosyanın tamamını getirir, çünkü iki araç da bir dosyanın yalnızca bir kısmını okuyamaz.

## Parolalar

Depo şifreliyse Navigator onun parolasını sorar (borg buna passphrase der) ve *Anahtarlıkta sakla* onu masaüstünün
anahtarlığında saklar. Parola araca ortamı üzerinden ulaşır (`RESTIC_PASSWORD`, `BORG_PASSPHRASE`), hiçbir zaman
başka programların görebileceği bir komut satırında değil.

Ortamınız araca parolasını zaten veriyorsa (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND` ve
benzerleri), hiçbir şey sorulmaz.

Eklenti restic depolarını kilitlemeden okur (`--no-lock`), böylece bir yedekleme sürerken de gezinebilir.
borg için 1.x komut satırı kullanılır.
