# Dil sunucuları

Dil sunucusu, tek bir dili -- Python, C, Rust, Go, TypeScript ve diğerleri -- anlayan ve bir metin yazılırken onda
neyin yanlış olduğunu söyleyen bir programdır. *Editör > Seçenekler > Dil sunucusu* açıkken düzenleyici metni o tür
dosyanın sunucusunda açar, yazdıklarınızı ona gönderir ve sunucunun bildirdiklerinin altını çizer. *Satır
numaraları* açıkken numaranın yanındaki bir işaret satırın durumunu gösterir: bir hata, bir uyarı ya da bir not.

Sunucu metindeki adları da bilir: her birinin nerede tanımlandığını, nerede kullanıldığını ve ne olduğunu.

| Tuş | Ne yapar |
|---|---|
| `Alt+Down` | Sonraki soruna gider, sondan başa döner; iletisi geçerken gösterilir |
| `Alt+Up` | Bir öncekine gider |
| `F12` | İmleçteki adın tanımlandığı yere gider, başka bir dosyadaysa onu açar -- bir projede (*projects* eklentisi), projenin penceresindeki bir sekmede; birkaç yer varsa bir kutuda sunulur |
| `Shift+F12` | İmleçteki adın kullanıldığı her yeri bir kutuda gösterir; birini seçince oraya gider |
| `Ctrl+Alt+Left` | Son `F12`'nin ya da başvurunun alındığı yere geri döner; yeniden basınca bir öncekine |
| `Ctrl+Shift+I` | Sunucunun imleçteki ad hakkında söylediklerini -- türünü, belgelerini -- bir sonraki tuşa kadar yanında gösterir |
| `Ctrl+Space` | İmlece gelebilecek adları altında bir kutuda gösterir; yazmak listeyi daraltır, `Enter` seçileni başlanmış adın yerine koyar. Tek bir tane varsa hemen yerine konur |
| `Ctrl+Shift+Space` | İmlecin içinde bulunduğu çağrıyı gösterir: parametrelerini, yazılmakta olanı ayrı tutarak |
| `Ctrl+Alt+L` | Metni sunucunun yaptığı gibi düzenler: girintiler, boşluklar, satır sonları. İşaretli bir blok varsa, sunucu yapabiliyorsa yalnızca onun satırlarını |
| `Shift+F6` | İmleçteki adı yeniden adlandırır: yeni adı sorar, sonra kullanıldığı her yerde değiştirir |
| `Alt+Enter` | Sunucunun burada yapmayı önerdiklerini -- imlecin altındaki sorunu düzeltmek, içe aktarmaları toparlamak -- bir kutuda gösterir; yapmak için birini seçin |

Bunların değiştirdiği her şey düzenleyicide değiştirilir, asla doğrudan diskte değil: değişikliğin ulaştığı ve açık
olmayan bir dosya kendi penceresinde açılır, metni değiştirilir ve kaydedilmeden bırakılır; böylece ona bakıp
kaydedebilir -- ya da orada, her dosya için bir adımda, geri alabilirsiniz. İçe aktarma gerektiren bir tamamlama onu
da aynı geri alma adımında getirir.

Bunların bir kısmı siz yazarken kendiliğinden gelir: bir `.` sonrasında adlar kutusu açılır, bir `(` sonrasında
çağrının parametreleri imlecin yanında görünür ve siz virgülleri yazdıkça birinden diğerine sizi izler -- hangi
karakterlerin bunu yaptığı sunucunun tercihidir.

Hepsi *Editör > Dil sunucusu* içinde ve metinde sağ tıklandığında *Dil sunucusu araçları* içinde bulunur; ayrıca
her sorunu, birini seçebileceğiniz bir kutuda listeleyen *Sorunlar* (`Ctrl+Alt+P`) da oradadır. Farenin altı çizili
bir sözcüğün üzerinde durması da iletisini gösterir. `Ctrl+Shift+I` ve `Ctrl+Shift+Space` Navigator'a yalnızca kitty
klavye protokolünü konuşan bir terminalde ulaşır; başka yerlerde menüyü kullanın.

Seçenek yeni bir düzenleyici için kapalıdır; *Seçenekler > Ayarlar > Dil sunucusu* içindeki *Dil
sunucusu* onu hepsi için açar. Hangi dosya için hangi sunucunun çalışacağını, `navigator.ini`'nin yanındaki ve
*Seçenekler > Dil sunucuları dosyası* ile açılan `lsp.ini` belirler:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Her bölüm bir [dosya maskesidir](../panels.md#dosya-maskeleri); dosyayla eşleşen ilk bölüm sunucuyu seçer.
- `command`, sunucunun komut satırıdır. Boş ya da `none`, o dosyalar için sunucu olmadığı anlamına gelir.
- `language`, dilin sunucuların bildiği adıdır.
- `roots`, bir projenin en üst klasörünü belirleyen dosyaları ya da klasörleri adlandırır; bunlar dosyanın
  klasöründen yukarı doğru aranır. Bir sunucu her proje için bir kez başlatılır, içindeki her dosya tarafından
  paylaşılır ve son dosyası kapatıldıktan bir dakika sonra durdurulur.

Dosya alışılmış sunucuları listeler: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` ve `jdtls`. Bunlar Navigator'ın parçası değildir: istediklerinizi
kurun. Kurulu olmayan bir sunucu, bir dosya onu ilk istediğinde bir kez bildirilir. Bir sunucuda yalnızca diskteki
dosyalar açılır; uzak bir sürücüdeki ya da bir arşivdeki dosya eskisi gibi düzenlenir.
