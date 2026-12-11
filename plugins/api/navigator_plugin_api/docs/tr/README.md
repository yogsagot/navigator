# API istemcisi

![API istemcisinde bir istek: yöntem ve URL, ortam, isteğin sayfaları ve geri gelen JSON](shots/api-request.svg)

API istemcisi HTTP istekleri gönderir ve geri geleni gösterir; Postman ve Bruno'nun yaptığı gibi. İstekleri Bruno'nun
tuttuğu biçimde tutar: bir **koleksiyon**, içinde `bruno.json` dosyası bulunan bir klasördür ve her istek bu klasördeki
bir `.bru` metin dosyasıdır; böylece bir koleksiyon bir panelde gezilebilir, git'te tutulabilir ve Bruno'da da
açılabilir.

Bir `.bru` dosyası üzerinde `Enter`, isteği kendi penceresinde açar. Gerisi *Araçlar > Eklentiler > API istemcisi*
altındadır:

| Öğe | Ne yapar |
|---|---|
| *Yeni istek...* | Panelin dizininde, bir kutuda adı verilen bir istek. Hiçbir koleksiyonda olmayan bir dizin koleksiyon yapılır |
| *cURL içe aktar...* | Yapıştırılan bir `curl` komutu, yeni bir istek olarak açılır |
| *Postman içe aktar...* | Bir Postman koleksiyonu (v2.1), panelin dizininde yeni bir klasörde koleksiyona dönüştürülür |
| *OpenAPI içe aktar...* | Bir OpenAPI 3 belgesi (JSON ya da YAML) koleksiyona dönüştürülür: her işlem için bir istek, her etiket için bir klasör, her sunucu için bir ortam |
| *Ortamlar...* | Panelin içinde bulunduğu koleksiyonun ortamları |
| *Geçmiş...* | Gönderilenler, en yenisi önce |

## İstek penceresi

Üst satırda yöntem, URL ve *Gönder* bulunur; altındaki satırda, isteğin `{{variables}}` değişkenlerinin doldurulduğu
**ortam**. Bunların altında isteğin sayfaları vardır:

- *Parametreler*: sorgu. URL'yi izler, URL de onu izler.
- *Başlıklar*: isteğin kendi başlıkları. Klasörlerinin ve koleksiyonun başlıkları (`folder.bru`, `collection.bru`)
  gönderilirken eklenir; çakışmada isteğin kendisininki geçerli olur.
- *Gövde*: türü -- yok, JSON, metin, XML, URL kodlu form ya da multipart form -- ve editördeki metni ya da alanları.
  Değeri `@file(path)` olan bir multipart alanı o dosyayı gönderir.
- *Kimlik doğrulama*: yok, *inherit* (klasörünki ya da koleksiyonunki), Basic, Bearer, bir başlıkta ya da sorguda bir
  API anahtarı, ya da belirteci bir kez alınıp süresi dolana kadar tutulan OAuth2 istemci kimlik bilgileri.
- *Değişkenler*: isteğin kendi değişkenleri.

Satırlardan oluşan bir sayfada `Ins` bir satır ekler, `Enter` onu düzenler, `Del` siler, `Space` ise satırı
gönderilen ile tutulan ama gönderilmeyen arasında değiştirir; listenin yanındaki düğmeler de aynısını yapar.

Sayfaların altında geri gelen durur: durum, geçen süre ve boyut, ardından gövde -- JSON girintili ve renkli, Markdown
ve HTML `F3`'ün gösterdiği gibi -- ve başlıklar. Hiçbir şeyin ayarlamadığı bir değişkenin adı ortamın yanında
gösterilir ve yazıldığı gibi gönderilir.

| Tuş | Ne yapar |
|---|---|
| `Ctrl+Enter` | İsteği gönderir. *İstek > Durdur* onu durdurur |
| `F2` | İsteği kendi `.bru` dosyasına kaydeder. Hiç kaydedilmemiş bir istek bir ad sorar |
| `F3` | Yanıtın gövdesi bir görüntüleyici penceresinde |
| `Shift+F3` | Bir JSON gövdesi, `F3`'ün veri ağacı olarak |
| `Shift+F2` | Yanıtın gövdesini bir dosyaya kaydeder |

*İstek > cURL olarak kopyala*, isteği değişkenleri doldurulmuş ve kimlik doğrulaması eklenmiş bir `curl` komutu olarak
panoya koyar. Kaydetme, pencerenin göstermediğini de korur: Bruno'da yapılmış bir koleksiyon, API istemcisinin
çalıştırmadığı betiklerini ve testlerini korur.

## Değişkenler ve ortamlar

URL'deki, bir başlıktaki, bir alandaki ya da gövdedeki `{{name}}`, istek gönderilirken, onu ayarlayan şunlardan ilkiyle
doldurulur: isteğin kendi değişkenleri, klasörlerininkiler (en yakını önce), seçilen ortam, sonra koleksiyonun
kendininkiler. `{{process.env.NAME}}` önce `bruno.json`'un yanındaki `.env` dosyasını, sonra Navigator'ın kendi
ortamını okur.

*Ortamlar...* koleksiyonun ortamlarını (`environments/NAME.bru`) ve her birinin değişkenlerini listeler. *Gizli*
olarak işaretlenen bir değişken değerini masaüstünün anahtarlığında tutar, asla dosyada değil: dosya yalnızca adını
verir, böylece bir koleksiyon parolaları ve belirteçleri olmadan paylaşılabilir. Anahtarlık yoksa, gizli bir değeri
aynı adla `.env` dosyasına yazın.

## Geçmiş

Gönderilen her istek, geri aldığıyla birlikte tutulur. *Geçmiş...* bunları listeler; süzgeç, içine yazılanı içeren
satırları tutar. `Enter` bir isteği gönderildiği gibi, kaydedilmemiş ve yanıtı gösterilmiş olarak açar; `F3` yanıtı
gösterir; `Del` girdiyi siler. *Seçenekler > Ayarlar* içindeki *Başlangıç* sayfasında bulunan *Geçmişi temizle*, Navigator'ın kendi geçmişlerini boşalttığı gibi onu da her başlangıçta boşaltır.

## Panellerde

*Sütun ayarları* içinde işaretlenen *Yöntem* sütunu, her isteğin yöntemini adının yanında gösterir. Bir `.bru`
dosyasına sağ tıklamak *API istemcisinde aç* ve *cURL olarak kopyala* seçeneklerini sunar; istek yazıldığı gibi.

## Ayarlar

*Seçenekler > Ayarlar > API istemcisi* zaman aşımını, yönlendirmelerin izlenip izlenmeyeceğini ve sertifikaların
denetlenip denetlenmeyeceğini, okunacak en büyük yanıt gövdesini, geçmişin kaç istek tutacağını ve bir `.bru` dosyası
üzerinde `Enter`'ın onu burada açıp açmayacağını içerir. Eklenti `httpx` gerektirir; o olmadan hiçbir şey gönderilmez
ve istek penceresi neyin kurulması gerektiğini söyler.
