# Posta

Posta eklentisi, posta dosyalarını Navigator'ın bir zip'i açtığı gibi açar: bir `.eml` (tek ileti) ya da bir `.mbox`
(çok iletili bir posta kutusu) üzerinde `Enter` içine girer. İçindekileri `F3` ile görüntüleyin, ekleri de `F5` ile
diğer panele kopyalayın. İçerideki hiçbir şey değiştirilemez.

## İçinde ne var

Bir `.mbox`, her ileti için bir dizin içerir; dizinler iletilerin dosyadaki sırasına göre numaralanır, tarih ve konuyla
birlikte: `12 2026-12-01 Kasım faturası`. Bir `.eml` aynı dosyaları doğrudan içerir.

| Dosya | Nedir |
|---|---|
| `message.txt` | Kimden ve kime olduğu, tarih ve konu, ardından iletinin metni |
| `message.html` | İletinin HTML sürümü, varsa (`F3` onu düzenlenmiş olarak gösterir) |
| `message.eml` | İletinin dosyadaki hâli, başlıklarıyla birlikte |
| Her ek | Kendi adıyla. Aynı adlı iki ek numaralanır (`data (2).csv`); adı olmayan bir ekin adı `attachment-N` olur |
| İletilmiş bir ileti | `Subject.eml` olarak; `Enter` sırası gelince onun da içine girer |

## Diğer posta dosyaları

Bu uzantılardan birine sahip olmayan bir posta dosyası -- Thunderbird'ün `Inbox` dosyası, bir Maildir'in tek bir dosyası --
üzerindeyken `Ctrl+PgDn` (`Dosya > Arşiv > Arşivi aç`) ile açılır.

Büyük bir posta kutusu açıldığında bir kez okunur; bu sırada `Esc` ile durdurulabilen bir kutu görünür.

## Ayarlar

`navigator.ini` içindeki `[plugin_mail] enter_opens_mail` (başta açık): kapalıysa, bir `.eml` ya da `.mbox` üzerinde
`Enter` onu diğer her dosya gibi posta programınızda açar; `Ctrl+PgDn` yine içine girer. Değişiklik bir sonraki
başlatmada geçerli olur.
