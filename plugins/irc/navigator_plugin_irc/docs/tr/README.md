# IRC istemcisi

![Bir IRC ağının penceresi: durumu, her kanal ve her özel sohbet için birer sekme, bir kanalın satırları ve yanında üyeleri, ve yazma satırı](shots/irc-channel.svg)

IRC istemcisi IRC'de mIRC gibi konuşur: her ağ için bir pencere, içinde ağın durumu için bir sekme ve her kanal ile
her özel konuşma (bir *özel sohbet*) için birer sekme. Bir kanalın üyeleri satırlarının yanında listelenir; alttaki
satıra yazılan, gösterilen sekmede söylenir ya da bir `/command` ise yürütülür. *Araçlar > Eklentiler > IRC
istemcisi* şunları içerir:

| Öğe | Ne yapar |
|---|---|
| *Bağlan...* | Tutulan bir ağ ya da yazılan bir sunucu (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`), alınacak takma adla |
| *Ağlar...* | Tutulan ağlar: sunucuları, takma adları, parolaları ve katıldıkları kanallar |
| *Aktarımlar* | DCC ile alınan ve gönderilen dosyalar, her birinin ne kadar ilerlediği ya da nasıl bittiği |

Zaten açık olan bir ağ yeniden açılmaz, öne getirilir. Port olmadan yazılan bir sunucuya 6697'de TLS ile ulaşılır;
bir portun önündeki `+` o portta TLS ister, 6697 ve 7000'de ise her zaman vardır.

## IRC penceresi

Sekmeler en üst satırdadır: önce ağın durumu, sonra kanallar ve özel sohbetler, açıldıkları sırayla. İçinde yeni
bir şey olan sekme işaretlenir; istemcinin artık içinde olmadığı bir kanal köşeli ayraç içinde gösterilir.
Sekmelerin altındaki satır kanalın konusudur, durum sekmesinde ise sunucu ve gecikmesi.

| Tuş | Ne yapar |
|---|---|
| `Enter` | Yazılanı söyler ya da `/command` komutunu yürütür |
| `Up`, `Down` | Bu sekmede daha önce yazılanlar |
| `Tab` | İmlecin önündeki sözcüğü tamamlar: bir takma ad (en son konuşanlar önce; satır başında ardından `: ` gelir), bir `#channel` ya da bir `/command`. Yeniden `Tab` bir sonrakini önerir |
| `PgUp`, `PgDn` | Satırları kaydırır; yukarı kaydırılmışken gelenler sağ altta sayılır |
| `Ctrl+End` | En yeni satıra dön |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Sonraki sekme, önceki |
| `Alt+1`...`Alt+9` | O numaralı sekme |
| `Ctrl+W` | Sekmeyi kapatır: kanaldan ayrılınır, özel sohbet unutulur; durum sekmesinde pencere kapanır |

Her sekme içinde yarım yazılanı saklar. Pencerenin *IRC* menüsünde *Katıl...*, *Özel sohbet aç...*, *Takma ad...*,
*Uzakta*, *Kanal listesi*, sekmeler, listenin imlecindeki takma ad için *Özel sohbet* ve *Whois takma ad*, *Yeniden
bağlan*, *Bağlantıyı kes* ve *Kapat* vardır; listedeki bir takma ad üzerinde `Enter` onunla özel sohbet açar. Bağlı
bir pencereyi kapatmak önce sorar, sonra çıkış mesajıyla ağdan ayrılır.

`/` ile başlamayan bir satır sekmeye söylenir. Aşağıdaki komutlar istemcinin kendisinindir; diğerleri sunucuya
yazıldığı gibi gönderilir (`/knock #channel`, `KNOCK #channel` olur), `//text` ise metni eğik çizgisiyle birlikte
söyler.

| Komut | Ne yapar |
|---|---|
| `/join #channel [key]` | Bir kanala katıl (`#` yazılmayabilir); virgülle birkaçına |
| `/part [#channel] [reason]` | Kanaldan ayrıl |
| `/msg nick text`, `/query nick [text]` | Özelden bir şey söyle; `/query` sekmesini açar |
| `/me text` | Bir eylem: *\* me el sallıyor* |
| `/notice target text`, `/ctcp nick command` | Bir bildirim, bir CTCP sorgusu (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Takma adı değiştir |
| `/topic [text]` | Kanalın konusunu göster ya da ayarla |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | At, yasakla (takma ad `nick!*@*` yapılır), ikisi birden |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | `@` ve `+` ver ya da al |
| `/mode [target] modes`, `/invite nick [#channel]` | Kipler; bir davet |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Birinin kim olduğu; bir kanalda kimlerin olduğu; sunucunun kanalları |
| `/away [text]`, `/back` | Bir mesajla uzakta, ve geri dönüş |
| `/dcc send nick [file]`, `/dcc chat nick` | Bir dosya gönderme, bir sohbet önerme (aşağıda *DCC*'ye bakın) |
| `/clear`, `/close` | Sekmeyi boşalt (burada, günlüğünü değil); kapat |
| `/quit [reason]` | Ağdan ayrıl; pencere kalır |
| `/raw line` | Sunucuya bir satırı olduğu gibi gönder |

Başkalarının gönderdiği kalın yazı ve renkler mIRC'nin gösterdiği gibi gösterilir (*mIRC renklerini göster* ayarı
bunları kapatır). Göndermek için kalın için `%B`, renk için `%C` ve bir renk numarası (`%C4red`), italik için `%I`,
altı çizili için `%U`, ters için `%R`, hepsini bitirmek için `%O` ve yüzde işareti için `%%` yazın: `Ctrl+B` ve
`Ctrl+K` Navigator'ın kendi tuşlarıdır.

Takma adı ya da *Vurgu sözcükleri* ayarındaki sözcüklerden birini anan satır bir vurgudur: öyle boyanır, sekmesi
işaretlenir, terminalin zili çalar ve terminal önde değilken bir masaüstü bildirimi bunu söyler. Özel bir mesaj da
vurgu sayılır.

## Ağlar

*Ağlar...* tutulan ağları listeler; bunlar eklentinin veri dizinindeki `networks.toml` dosyasındadır
(`~/.local/share/navigator/plugin-data/irc/`). *Ekle...* ve *Düzenle...* bir ağı açar:

- *Sunucular*: sırayla denenir, aralarında virgül, *Bağlan...* kutusunun aldığı gibi yazılır.
- *Takma ad* ve *Yedek takma adlar*: alınan takma ad ve o alınmışsa denenenler (sonra sonuna `_` eklenmiş takma ad).
  Boş bırakılırsa takma ad, *Takma ad* ayarındakidir.
- *Kullanıcı adı*, *Gerçek ad*: `WHOIS` komutunun gösterdikleri.
- *SASL*: herhangi bir yere katılmadan önce ağın hizmetlerinde oturum açmak -- *Hesap* (yoksa takma ad) ve parolasıyla
  *PLAIN*, ya da istemcinin *Sertifika* dosyasıyla *EXTERNAL* (anahtarıyla birlikte bir PEM dosyası; TLS de bunu
  sunar).
- *Sunucu*, *SASL* ve *NickServ* parolaları: masaüstünün anahtarlığında tutulur, asla dosyada değil. Anahtarlık
  yoksa hiçbir şey tutulmaz, SASL ve NickServ parolaları ağa bağlanırken sorulur.
- *Otomatik katıl*: bağlandıktan sonra katılınan kanallar, aralarında virgül; anahtarlı bir kanal için
  `#channel key`.
- *Komutlar*: bağlandıktan sonra, katılmadan önce yazılır: `/mode me +x; /msg HostServ ON`, aralarında `;`.
- *NickServ'e tanıt*: SASL'siz bir ağ için bağlandıktan sonra NickServ'e `IDENTIFY` gönderilir.
- *Açılışta bağlan*: Navigator başladığında bağlanılır (*Açılışta bağlan* ayarı açıkken).

Kopan bir bağlantı, her seferinde uzayan bir beklemeden sonra yeniden kurulur ve katılınmış kanallara yeniden
katılınır. İki dakika sessiz kalan bir sunucuya orada olup olmadığı sorulur; iki dakika daha sessiz kalırsa
bırakılır ve yeniden bağlanılır. Gönderilenler sunucunun hızında çıkar, böylece uzun bir yapıştırma flood sayılmaz.

*Seçenekler > Masaüstünü kaydet* her ağın penceresini ve sekmelerini saklar: masaüstünü yüklemek yeniden bağlanır ve
kanallara yeniden katılır.

## Günlükler

Her sekmenin satırları, eklentinin veri dizininde `logs/NETWORK/TAB/YYYY-MM-DD.log` dosyasına düz metin olarak, her
satır bir satıra -- `12:00:05 <ada> morning all` -- yazılır; `F3` bunu gösterir. Bir sekme yeniden açıldığında son
satırları günlüklerinden geri okunur, bir *Günlükten satırlar* satırının üstüne. *Her sekmeyi günlüğe yaz*
günlükleri kapatır.

## DCC

DCC dosyaları ve sohbetleri, sunucu olmadan doğrudan iki istemci arasında gönderir.

- Önerilen bir dosya adı ve boyutuyla sorulur. Kabul edilirse *İndirme dizini* dizinine gider -- yoksa masaüstünün
  indirme dizinine, o da yoksa eklentinin veri dizinindeki `downloads` dizinine --; orada aynı adda bir dosya varsa
  kendine ait bir adla; orada o adda daha kısa bir dosya varsa geri kalanı istenir.
- `/dcc send nick file` ya da bir panelin sağ tık menüsünde bir dosya üzerinde *IRC DCC ile gönder...* bir dosya
  önerir; tek başına `/dcc send nick` hangisi olduğunu sorar, önce panelin imlecindeki dosyayı önererek.
- `/dcc chat nick` ya da önerilip kabul edilen bir sohbet, `=nick` adında bir sekme açar; burada yazılanlar doğrudan
  karşı tarafa gider.
- *Aktarımlar* her aktarımı listeler: alınan (`<-`) ya da gönderilen (`->`), ne kadarı, ne hızda, ya da nasıl
  bittiği. `Del` imlecin altındakini iptal eder.

Bir yönlendiricinin arkasında, öteki istemcinin buna ulaşması gerekir: *DCC portları* ayarını (`5000-5010`) yapın ve
bunları bu bilgisayara yönlendirin, *DCC adresi* ayarını da dışarıdan görünen adrese ayarlayın.

## Ayarlar

*Seçenekler > Ayarlar > IRC istemcisi* sayfasında varsayılan *Takma ad* ve *Gerçek ad*, *Çıkış mesajı*, *Vurgu
sözcükleri* (aralarında virgül), her satırın zamanının nasıl gösterileceği (*Zaman biçimi*, `%H:%M` gibi; hiç
gösterilmemesi için boş), her sekmenin kaç satır tuttuğu ve anahtarlar vardır: *mIRC renklerini göster*, *Vurguda
zil çal*, *Vurguda bildir*, *Her sekmeyi günlüğe yaz* ve *Açılışta bağlan*; ayrıca DCC'nin *İndirme dizini*, *DCC
portları* ve *DCC adresi*.
