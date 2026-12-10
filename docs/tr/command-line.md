# Navigator'ı başlatmak

Komut `nav`'dır:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` ve `RIGHT` iki panelin açılacağı dizinlerdir. Biri verilirse iki panel de orada açılır; hiçbiri verilmezse
ikisi de geçerli dizinde açılır. Her biri diskten başka bir yerin adresi de olabilir; örneğin
`sftp://user@host/dir` ya da `trash:///` veya bir [eklentinin](plugins.md) eklediği `ftp://host/` gibi bir adres; bkz.
[Disk dışındaki yerler](drives.md).

Komut satırında verilen bir seçenek yalnızca o oturum için geçerlidir. [Ayarların](settings.md) önüne geçer ve
onlara hiçbir zaman geri yazılmaz.

## Dosyalar ve yerler

| Seçenek | Ne yapar |
|---|---|
| `-e FILE`, `--edit FILE` | Başlangıçta dosyayı [düzenleyicide](editor.md) açar. Daha çok dosya için birden fazla kez verin. Henüz var olmayan bir ad, kaydettiğinizde oluşturulur |
| `--config PATH` | Ayarları `~/.config/navigator/navigator.ini` yerine başka bir dosyadan okur ve oraya kaydeder |
| `--database PATH` | Geçmişleri ve yer imlerini `~/.local/state/navigator/navigator.db` yerine başka bir dosyada tutar |
| `--version` | Sürümü ve Navigator'ın hangi kopyasının kurulu olduğunu yazar ve çıkar |

`navigator.ini`'nin yanında duran dosyalar -- [kullanıcı menüsü ve dosya ilişkilendirmeleri](user-menu.md), tuş
atamaları, paletler -- `--config` ile taşınmaz: `~/.config/navigator` içinde kalırlar.

## Renkler ve karakterler

| Seçenek | Ne yapar |
|---|---|
| `--theme NAME` | Başka bir renk şeması kullanır |
| `--list-themes` | Renk şemalarının adlarını yazar ve çıkar |
| `--palette dos` | Terminalin kendi renk şeması ne olursa olsun her rengi DOS Navigator'ın VGA kartının gösterdiği gibi gösterir |
| `--palette terminal` | On altı rengi terminalin kendi renk şemasına bırakır |
| `--reprogram-palette` | Başka hiçbir yolla renk verilemeyen bir terminal için, Navigator çalışırken terminalin on altı rengini DOS'unkilere ayarlar |
| `--colors DEPTH` | Terminalin kaç renk gösterdiği: `mono`, `8`, `16`, `256` ya da `truecolor`. `auto`, `$COLORTERM` ve `$TERM`'e göre karar verir |
| `--glyphs SET` | Terminalin yazı tipinin hangi karakterleri çizdiği: `ascii` çerçeveleri `+` ve `-` ile çizer, `unicode` kutular çizer, `nerd` bir Nerd Font için her dosya adının yanına bir simge ekler. `auto` tahmin eder |
| `--marks LOOK` | Onay kutularının ve seçenek düğmelerinin görünümü: `dos` `[X]` ve `(•)`, `brackets` `[✓]` ve `(●)`, `boxes` ise ayraçsızdır |
| `--charset NAME` | UTF-8 olmayan bir terminalin karakter kümesi; örneğin `koi8-r`, `cp866` ya da `iso8859-2`. Verilmezse yerel ayarınki kullanılır |
| `--graphics HOW` | Görüntüleyicinin bir resmi nasıl çizdiği: `kitty`, `sixel` ya da baytlarını göstermek için `none`. Verilmezse terminale sorulur |
| `--no-dim-modal` | Bir iletişim kutusunun arkasındakini soluk değil, tam renkli bırakır; `--dim-modal` bunu yeniden açar |

[Tuşlar ve renkler](customizing.md#renkler) temalar hakkında daha fazlasını anlatır.

## Dil ve yön

| Seçenek | Ne yapar |
|---|---|
| `--language CODE` | Başlıkların ve iletilerin dili; örneğin `lv`, `ru`, `ja` ya da `en`. Verilmezse ayarlardaki *Dil*, o da yoksa `$LANG` kullanılır |
| `--direction auto` | Dil İbranice ya da Arapça gibi sağdan sola yazılıyorsa ekranı aynalar. Seçenek verilmezse ayarlardaki *Metin yönü* kullanılır; başlangıçta bu değerdedir |
| `--direction rtl` | Dil ne olursa olsun ekranı sağdan sola okunacak biçimde aynalar |
| `--direction ltr` | Ekranı hiçbir zaman aynalamaz |
| `--bidi app` | Navigator sağdan sola metni göndermeden önce kendisi yerleştirir. Seçenek verilmezse terminal tanınır ve doğru yol seçilir |
| `--bidi words` | Sağdan sola her kelime ters çevrilmiş olarak gönderilir; kitty gibi onu yeniden çeviren bir terminal için |

Aynı seçenekler ayarların [Arayüz](settings.md#arayüz) sayfasında da vardır.

## Bir şeyler ters gittiğinde

| Seçenek | Ne yapar |
|---|---|
| `--on-error dialog` | Beklenmeyen bir hata, ayrıntılarını içeren bir kutu gösterir ve devam edebilirsiniz |
| `--on-error crash` | Beklenmeyen bir hata Navigator'dan çıkar ve ayrıntılarını yazar |

Her iki durumda da hata, veritabanının yanındaki `errors.log`'a eklenir: `~/.local/state/navigator` içinde ya da
`--database`'in belirttiği dizinde. Ayarların [Sistem](settings.md#sistem) sayfasında da aynı seçenek vardır.

## Navigator'ın içinde

Navigator'ın kendi komut satırına `nav` yazmak ikinci bir kopya başlatmaz: Navigator'ın zaten çalıştığını ve
`Ctrl+O`'nun ona geri döndürdüğünü söyler.
