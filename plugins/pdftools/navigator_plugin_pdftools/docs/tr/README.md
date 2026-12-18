# PDF araçları

PDF araçları paneldeki seçili PDF dosyaları üzerinde çalışır: işaretli olanlar ya da imlecin altındaki dosya.
`Araçlar > Eklentiler > PDF araçları` altında bulunurlar; *Sayfaları döndür* ve *Sayfaları çıkar* bir PDF'in sağ tık
menüsünde de (*Eklentiler* altında) yer alır.

Her yeni dosya özgün dosyanın yanına, aynı dizine yazılır ve var olan bir dosyanın üzerine asla yazılmaz: alınmış bir
ada bir numara eklenir, örneğin `merged (2).pdf`. Tek istisna, *Özgün dosyanın yerine yaz* ile kullanılan
*Sayfaları döndür* işlemidir. Bir dosya ya bütünüyle yazılır ya da hiç yazılmaz; uzun bir işlem ilerlemesini gösterir ve
durdurulabilir.

## Birleştir

`Birleştir...` seçili PDF'lerin (iki veya daha fazla) sayfalarını yeni bir dosyada art arda koyar. Kutu onları
sayfalarının izleyeceği sırayla listeler: birini *Yukarı taşı* ve *Aşağı taşı* ile taşıyın ve yeni dosyaya bir ad
verin (başlangıçta `merged.pdf`).

## Sayfalara böl

Seçili her PDF'in her sayfası ayrı bir dosya olur: `report.pdf`, `report-001.pdf`, `report-002.pdf` ve benzerlerini
verir.

## Sayfaları çıkar

Hangi sayfaları istediğinizi sorar, sonra onları yazıldıkları sırayla, adlarını taşıyan yeni bir dosyaya yazar:
`report-p1-3,5.pdf`. Sayfalar bir yazdırma iletişim kutusundaki gibi yazılır: `1-3, 5, 8-` 1'den 3'e kadar sayfalar,
5. sayfa ve 8. sayfadan sona kadar demektir; `3,1` 3. sayfayı 1. sayfanın önüne koyar.

## Sayfaları döndür

Hangi sayfaları (başlangıçta tümü) ve hangi yöne döndüreceğinizi sorar: saat yönünde 90 derece, 180 derece ya da
saatin tersine 90 derece. Sonuç `report-rotated.pdf` dosyasına ya da *Özgün dosyanın yerine yaz* ile dosyanın kendi
üzerine yazılır.

## Şifrele ve şifreyi çöz

`Şifrele...` iki kez parola ister ve açılırken bu parolayı soran `report-encrypted.pdf` dosyasını yazar. `cryptography`
Python paketi kuruluysa AES-256 kullanır; kurulu değilse daha zayıf olan RC4 kullanılır ve size bu söylenir.

`Şifreyi çöz...` seçili şifreli PDF'lerin parolasını sorar ve parolasız bir `report-decrypted.pdf` yazar.

Parola gerektiren bir PDF birleştirilemez, bölünemez, ondan sayfa çıkarılamaz ve döndürülemez: önce şifresini çözün.
