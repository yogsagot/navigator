# Cron

cron eklentisi bu bilgisayarda bir zamanlamaya göre çalışan her şeyi tek bir pencerede gösterir: kendi crontab'ınızı,
sistemin crontab'larını (`/etc/crontab` ve `/etc/cron.d`) ve systemd'nin zamanlayıcılarını, sistemin olanları da
sizinkiler de.

## Pencere

`Araçlar > Eklentiler > Cron işleri ve zamanlayıcılar...` onu açar. Her satır bir iş ya da bir zamanlayıcıdır;
sırada ilk çalışacak olan en üsttedir:

| Sütun | Ne gösterir |
|---|---|
| *Sonraki* | Bir sonraki ne zaman çalışacağı, zamanlamadan hesaplanır (zamanlayıcı için systemd'nin söylediği gibi); açılışta çalışan bir iş için `@reboot` |
| *Zamanlama* | cron zamanlaması (`*/15 * * * *`, `@daily`) ya da *zamanlayıcı* |
| *Kullanıcı* | Kimin olarak çalıştığı |
| *Kaynak* | Sizinkiler için `crontab`, sistem dosyasının adı ya da zamanlayıcının birimi (kendi zamanlayıcılarınız için *(sizin)*) |
| *Komut* | Ne çalıştığı ya da bir zamanlayıcının başlattığı hizmet |

Bir satırın araç ipucu, bir zamanlayıcının en son ne zaman çalıştığını ve bir işin hangi dosyanın hangi satırında
olduğunu söyler. Zamanlamasına göre bir daha çalışmayacak bir iş soluk gösterilir. `Ctrl+R` her şeyi yeniden okur.

## Tuşlar

| Tuş | Ne yapar |
|---|---|
| `F4`, `Enter` | *Düzenle*: crontab'ınızı ya da işin bulunduğu sistem dosyasını Navigator'ın düzenleyicisinde açar |
| `Ins` | *Yeni*: crontab'ınızı düzenleyicide, bir işin nasıl yazıldığını anlatan bir satırla açar |
| `F3` | *Günlük*: bir zamanlayıcının hizmetinin günlüğü, görüntüleyicide izlenir (cron işlerinin çıktısını sistem günlüğüne yazar ya da postalar) |
| `F5` | *Şimdi çalıştır*: bir zamanlayıcının hizmeti hemen başlatılır; bir cron işinin komutu ise okuyup çalıştırmanız için komut satırına konur |

## Crontab'ınızı düzenlemek

Kendi işlerinizden birinde `F4` (ya da `Ins`) crontab'ınızı düzenleyicide açar. Onu kaydettiğinizde (`F2`), `crontab`
ile kurulur ve pencere onu yeniden okur. cron onu reddederse -- bir zamanlamada bir hata varsa -- cron'un söyledikleri
gösterilir ve hiçbir şey değişmez: satırı düzeltin ve yeniden kaydedin.

Sistemin crontab'ları oldukları gibi açılır; onları kaydetmek root gerektirir ve düzenleyici bunu önerir (*Root
olarak*). Bir zamanlayıcı bir systemd birimidir: onu `Araçlar > Eklentiler > Hizmetler` içinde (`F4`) düzenleyin.
