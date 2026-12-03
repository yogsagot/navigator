# Root olarak çalışma

Diskinizdeki bir adım izniniz olmadığı için reddedildiğinde, Navigator onu root olarak yeniden yapabilir.
Parolanızı `sudo` aracılığıyla sorar ya da sormayı `pkexec`'e bırakır. Parola saklanmaz, ama root erişimi son
adımından sonra birkaç dakika açık kalır ve Navigator kapanınca kapanır.

## Root olarak sorusu

Kopyalama, taşıma, silme, yeniden adlandırma, dizin ya da bağlantı oluşturma, öznitelikleri değiştirme,
düzenleyicide kaydetme ya da bir dosyayı okuma reddedildiğinde, ileti *Root olarak* seçeneğini sunar: kopyalama ya
da silmede olduğu gibi devam edilecek başka dosyalar varsa *Atla* ve *İptal* yanında, aksi hâlde yalnızca *İptal*
yanında. Onu seçin, parolanızı verin; adım root olarak yeniden yapılır -- aynı işlemin sonraki her adımı da, bir
daha sormadan.

Okumanıza izin verilmeyen bir dizine girmek de aynı soruyu sorar. Yanıtlandığında panel dizini root olarak
listeler: yolu `root:///path` olarak gösterilir ve kopyalama, silme, görüntüleme, düzenleme ve geri kalanı orada
da her yerdeki gibi çalışır. *Panele al* ve *Katı bağlantıları göster* gibi root olarak değil de sizin adınıza
çalışacak komutlar orada soluk gösterilir. Okumanıza izin verilen bir dizine çıkmak paneli diske geri götürür.

## Root erişimi

*Araçlar > Root erişimi al*, parolayı bir kez sorar ve root erişimini açık tutar: kapatılana kadar, okumanıza izin
verilmeyen bir dizin sormadan root olarak açılır ve [konsol](console.md) paneli izleyen bir root kabuğu çalıştırır.
Açıkken menü çubuğunda saatin yanında, menü çubuğu gizliyken ya da konsol gösterilirken tuş çubuğunda *ROOT*
gösterilir.

*Araçlar > Root erişimini kapat* -- root erişimi açıkken yeniden adlandırılan aynı öğe -- ya da *ROOT* üzerine bir
tıklama onu kapatır: root olarak gezinen paneller diske geri döner ve konsol sizin kendi kabuğunuza geri döner.

Root erişimi bir süre kullanılmadığında da kendiliğinden kapanır; Navigator kapanınca da her zaman kapanır.

## Ayarlar

Ayarların [Sistem](settings.md#sistem) sayfasında:

- *Root erişimi* root olmanın yolunu seçer: *Otomatik* `sudo` kullanır, o yoksa `pkexec`; *sudo* ve *pkexec*
  o programı kullanır; *Asla önerme* bunu kapatır. *Asla önerme* ile ya da iki program da kurulu değilse hiçbir
  şey *Root olarak* seçeneğini sunmaz.
- *Boştayken root açık kalsın*, root erişiminin son adımından sonra kaç dakika açık kalacağıdır. `0` ile her işlem
  biter bitmez kapanır.

Navigator zaten root olarak çalışıyorsa hiçbir şey sunulmaz: her adım root'undur.
