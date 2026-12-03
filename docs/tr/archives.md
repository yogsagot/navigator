# Arşivler

Navigator bir arşivi dizin olarak gösterir: bir zip ya da tar dosyası üzerinde `Enter` içine girer ve içindeki
dosyalar diğerleri gibi görüntülenip dışarı kopyalanabilir. Bu sayfa arşivleri açmak, oluşturmak ve açıp
çıkarmakla ilgilidir.

## Arşiv açma

![Bir panelde ayrıntılı görünümde açılmış bir zip dosyası: dizinleri ve dosyaları boyut, sıkışık boyut, oran ve tarihleriyle, ayrıca imleçteki dosyanın sıkışık boyutu ve oranı](shots/open-archive.svg)

Bir arşiv üzerinde `Enter` ya da `Ctrl+PgDn` içine girer; en üstteki `..` yeniden dışarı çıkarır. `Enter` bir
arşivi adından tanır: `.zip`, `.tar.gz`, `.7z`, `.deb` ve benzerleri. *Dosya > Arşiv > Arşivi aç* ya da
`Ctrl+PgDn`, imleçteki dosyayı adı ne olursa olsun arşiv olarak açar; statik bir kütüphanenin (`.a`) ya da
`Enter`'in çalıştıracağı bir AppImage'ın içine böyle bakılır. Ayarların [Dosya
panelleri](settings.md#dosya-panelleri) sayfasında *ENTER arşivi açar* işaretli değilse bunu yalnızca `Ctrl+PgDn`
yapar.

İçerideyken `F5` dosyaları dışarı kopyalar. Biçim değiştirilebiliyorsa `F8` dosyaları siler ve dosyalar içeri de
kopyalanabilir. Ayrıntılı görünüm her dosyanın sıkışık boyutunu ve ne kadar sıkıştırıldığını gösterir.

| Biçim | Gerektirdiği | Değiştirilebilir mi |
|---|---|---|
| ZIP, TAR ve gzip, bzip2 ya da xz ile sıkıştırılmış TAR | Hiçbir şey | Evet |
| gzip, bzip2, xz ya da lzma ile sıkıştırılmış tek bir dosya | Hiçbir şey | Yalnızca o tek dosya |
| zstd ile sıkıştırılmış TAR ya da tek bir dosya | Python 3.14'ten önce `zstd` programı | Evet; tek dosyada yalnızca o dosya |
| 7Z | 7-Zip (`7z`, `7zz` ya da `7za`) | Evet |
| RAR | `unrar` ya da 7-Zip'in `7z` veya `7zz` programı | Yalnızca RARLAB'ın `rar` programıyla |
| Debian ve RPM paketleri, CPIO, statik kütüphaneler (`.a`) | Hiçbir şey | Hayır |
| SquashFS kalıpları ve AppImage'lar | squashfs-tools'tan `unsquashfs` | Hayır |

Bir program eksik olduğunda `Enter`, dosyayı çalıştırmak yerine hangisinin kurulacağını söyler. Parolalı bir arşiv
parolayı sorar.

## Arşivi sınama

*Dosya > Arşiv > Arşivi sına*, bir arşivin içindeyken seçili dosyaları baştan sona okur ve her birini denetler;
imleç `..` üzerindeyken ve hiçbir şey işaretli değilken arşivin tamamını denetler. Denetimi geçemeyen dosyanın adı
verilir. [Çıkarma](#dosyaları-çıkarma) kutusundaki *Yalnızca sına* aynı şeyi dışarıdan yapar.

## Arşiv oluşturma

`Shift+F1` ya da *Dosya > Arşiv > Arşiv oluştur*, seçimi yeni bir arşive sıkıştırır.

![Arşiv oluştur kutusu: arşivin adı, türü, sıkıştırma ve üç seçenek](shots/create-archive.svg)

- *Arşivle* arşivin adıdır. Satır diğer panelin diziniyle açılır; dizin içermeyen bir ad arşivi geçerli dizinde
  oluşturur. *Ağaç* dizini bir ağaçtan seçer. Arşiv zaten varsa, ona eklemek mi yoksa onu değiştirmek mi
  istediğiniz sorulur.
- *Arşiv türü* biçimi seçer. Adın sonu türü izler ve bir son yazmak türü seçer. Kurulu olmayan bir program
  gerektiren tür soluk gösterilir ve düğmelerin üstündeki satır hangisi olduğunu söyler.
- *Sıkıştırma*, *Yok*'tan *Ultra*'ya kadar zamanı boyuta karşı değiş tokuş eder. Bir biçimde bulunmayan düzeyler
  soluk gösterilir; düz TAR'ın hiç düzeyi yoktur.
- *Parola* arşivi şifreler. 7-Zip kuruluysa ZIP ve 7Z için, ayrıca RAR için kullanılabilir. Parolayı ikinci kez
  yazmanız istenir.

Seçenekler:

- *Yolları koru*, arşivin içinde yalnızca her dosyanın adını değil, dizinlerini de tutar.
- *Dosyaları taşı*, dosyaları arşive girdikten sonra siler.
- *Bağlantıları izle*, bağlantının kendisini değil, gösterdiği şeyi sıkıştırır.

## Dosyaları çıkarma

![Dosyaları çıkar kutusu: nereye çıkarılacağı, işaretli Yollarla çıkar, Yalnızca sına ve Tamam, İptal, Ağaç ve Yardım düğmeleri](shots/extract.svg)

Bir arşiv üzerinde `Shift+F2` ya da *Dosya > Arşiv > Arşivi çıkar*, onu adını verdiğiniz dizine açar. Bir arşivin
içindeyken *Şuraya çıkar* seçimi açar.

- *Yollarla çıkar* arşivin dizinlerini oluşturur. Bu olmadan her dosya doğrudan hedef dizine gider.
- *Yalnızca sına* arşivi hatalara karşı denetler ve hiçbir şey yazmaz.

*Ağaç* hedef dizini bir ağaçtan seçer.
