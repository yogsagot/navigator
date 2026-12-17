# Asistan

Asistan eklentisi, Anthropic'in yapay zekâ modeli Claude'dan dosyaları açıklamasını, tarif ettiğiniz iş için bir kabuk komutu yazmasını ve commit iletileri yazmasını ister. Yalnızca komutlarından birini seçtiğinizde bir şey gönderir ve bir oturumun ilk isteğinden önce ne gönderdiğini söyler.

Claude Console'dan (`console.anthropic.com`) alınmış bir Anthropic API anahtarı gerekir. Anahtarı `Seçenekler > Ayarlar > Asistan` içinde *API anahtarı...* ile ya da `ANTHROPIC_API_KEY` ortam değişkeninde ayarlayın. Anthropic'in komut satırı aracında oturum açılmışsa (`ant auth login`), hiçbir anahtar ayarlanmadığında o kullanılır. İstekler anahtarın hesabına faturalanır.

## Komutlar

| Komut | Nerede | Ne yapar |
|---|---|---|
| *Bu dosyayı açıkla* | `Araçlar > Eklentiler > Asistan`, bir dosyanın sağ tık menüsü (*Eklentiler* altında) | İmlecin üzerindeki dosyayı gönderir ve Claude'un açıklamasını görüntüleyicide açar: dosyanın ne olduğu, nasıl kurulduğu, nelerin göze çarptığı |
| *Bu dosyayı özetle* | Aynı yerler | Dosyanın özü birkaç cümlede ve ana noktaları |
| *Tanımdan komut...* | `Araçlar > Eklentiler > Asistan` | Komutun ne yapması gerektiğini sorar ve Claude'un yazdığı komutu, ne yaptığını söyleyen bir notla birlikte komut satırına koyar. **Çalıştırılmaz**: okuyun, gerekirse değiştirin ve `Enter`'a kendiniz basın |
| *İleti öner (Asistan)...* | git eklentisinin Commit penceresi, `Git` menüsü | Hazırlanmış olanı (`git diff --cached`) gönderir ve Claude'un yazdığı iletiyi ileti satırına koyar. Commit etmeden önce düzenleyin |

*Açıkla* ve *Özetle* yanıtları Navigator'ın önbellek dizininde tutulan Markdown sayfalarıdır; bu yüzden onları `Görüntüleme geçmişi` içinden yeniden açabilirsiniz.

## Ne gönderilir

- *Açıkla* ve *Özetle*: dosyanın adı ve metni. Ayarlardaki sınırdan (başlangıçta 256 KiB) büyük bir dosya için size sorulur: ilk kısmını gönderebilir ya da hiçbir şey göndermeyebilirsiniz. İkili dosyalar gönderilmez.
- *Tanımdan komut*: yazdığınız metin, etkin panelin dizin yolu, kabuğunuzun ve işletim sisteminizin adı. Dosya adı da dosya içeriği de gönderilmez.
- *İleti öner*: hazırlanmış değişiklikler, aynı sınıra kadar.

Her Navigator oturumunun ilk isteği, göndermeden önce neyin gönderileceğini ve modeli belirterek sorar. Navigator başlarken, bir dizin listelenirken ya da bir dosyayı görüntülediğinizde hiçbir şey gönderilmez.

Model yanıt vermeyi reddettiğinde bu size bildirilir. Opus ve Sonnet ile istek, Anthropic'in sunucu tarafındaki yedeğini taşır: bir model güvenlik nedeniyle reddederse, aynı istek içinde Anthropic'in seçtiği başka bir model yanıt verir.

## Ayarlar

`Seçenekler > Ayarlar > Asistan`:

| Ayar | Ne yapar |
|---|---|
| *Model* | Claude Opus 5.5 (en yetenekli, başlangıçta), Sonnet 5.5 (daha hızlı, yarı fiyatına) ya da Haiku 5.5 (en hızlı ve en ucuz) |
| *Çaba* | Modelin yanıtlamadan önce ne kadar düşündüğü. Başlangıçta *Orta*; *Yüksek* daha yavaştır ve daha pahalıdır, *Düşük* daha çabuktur |
| *Gönderilen en çok boyut* | Bir dosya için sorulmasına yol açan sınır, KiB cinsinden |
| *Oturumun ilk isteğinden önce sor* | Kapalıyken, bir dosya çok büyük olmadıkça hiçbir şey sorulmaz |
| *API anahtarı...* | Anahtarı ayarlar; *Anahtarlıkta sakla* işaretliyse masaüstünün anahtarlığında, değilse `navigator.ini` içinde düz metin olarak tutulur. Boş bir anahtar onu kaldırır. Yanındaki satır, kullanılan anahtarın nereden geldiğini söyler |
