# Kasalar

Kasalar eklentisi şifreli kasaları bir panelde açar: parolayı verirsiniz, panel de içindeki dosyaları şifresi çözülmüş olarak gösterir; onlarla herhangi bir dizindeki gibi çalışabilirsiniz. Kasayı kilitlemek onu yeniden kapatır.

| Tür | Kasa nedir | Gerekenler |
|---|---|---|
| gocryptfs | `gocryptfs.conf` içeren bir dizin | `gocryptfs` ve FUSE |
| CryFS | `cryfs.config` içeren bir dizin | `cryfs` ve FUSE |
| VeraCrypt | Bir birim dosyası, `.hc` (veya TrueCrypt'in `.tc` dosyası) | `veracrypt` ve bağlama izni (bunu sudo aracılığıyla ister) |

Programı kurulu olmayan bir tür, neyin kurulacağını söyler.

## Açma

- Bir kasanın `gocryptfs.conf` veya `cryfs.config` dosyasında ya da bir VeraCrypt biriminde `Enter`.
- `Disk > Eklentiler > Şifreli kasalar > Kasa aç...`: imlecin altındaki kasa ya da panelin içinde bulunduğu kasa dizini.
- Bir kasanın sağ tık menüsündeki (*Eklentiler* altında) *Kasa aç...*.

Parola bir kutuda sorulur (yanlışsa yeniden) ve araca gizlice verilir: diğer kullanıcıların görebileceği bir komut satırında asla görünmez. Kasa, Navigator'a ait özel bir dizinde açılır ve panel oraya gider. Açık kasalar `Alt+F1`/`Alt+F2` kutusunda listelenir.

## Kilitleme

`Disk > Eklentiler > Şifreli kasalar > Kasayı kilitle` panelin içinde bulunduğu kasayı kilitler (veya birkaçı açıksa hangisi olduğunu sorar), *Tümünü kilitle* ise hepsini kilitler. İçindeki her panel önce kasanın bulunduğu dizine geri döner, böylece hiçbir şey onu açık tutmaz; bir an için hâlâ meşgul olan bir kasa yeniden denenir.

Navigator kapandığında açtığı kasalar kilitlenir. Normal şekilde bitmemiş bir oturumun açık bıraktığı bir kasa bir sonraki başlangıçta toparlanır.

## Ayarlar

`navigator.ini` içinde, `[plugin_vaults]` altında:

| Ayar | Ne yapar |
|---|---|
| `enter_opens_vault` | Bir kasanın yapılandırma dosyasında veya biriminde `Enter` kasayı açar (başta açık); kapalıyken `Enter` onu herhangi bir dosya gibi açar |
| `lock_on_exit` | Navigator kapandığında açık kasaları kilitle (başta açık) |
