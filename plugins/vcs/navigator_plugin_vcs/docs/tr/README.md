# Sürüm denetimi

Sürüm denetimi eklentisi, git eklentisinin git için yaptığı gibi, Mercurial, Subversion ve Jujutsu çalışma kopyalarındaki dosyaları panellerde işaretler. Bir çalışma kopyasının dizininde değişen her öğe, adının ardından `Seçenekler > Renkler` içindeki *VCS* renklerinde bir harf alır:

| Harf | Anlamı |
|---|---|
| `M` | Değiştirilmiş |
| `A` | Eklenmiş |
| `D` | Silinmiş ya da diskte eksik |
| `R` | Yeniden adlandırılmış ya da yerine başkası konmuş |
| `U` | Çakışmada |
| `?` | İzlenmeyen (Mercurial ve Subversion; Jujutsu her dosyayı izler) |
| `!` | Yok sayılan, ayarlarda bu istendiğinde |

Bir dizin, altında değişenlerin en güçlü harfini alır; böylece bir değişikliği en üstten aşağıya doğru izleyebilirsiniz.

Harfler, panel dizinini okuduğunda arka planda `hg status`, `svn status` ya da `jj diff --summary` çalıştırılarak okunur: panel bunları beklemez, harfler bir an sonra görünür. Panel her yeniden okunduğunda (`Ctrl+R`, bir kopyalamadan sonra, bir dosya kaydedildiğinde) yeniden okunurlar. Çalışma kopyasına hiçbir şey yazılmaz ve bir sunucudan hiçbir şey istenmez: Subversion'ın durumu yalnızca çalışma kopyasınındır. Jujutsu, her `jj` komutunun yaptığı gibi, önce çalışma kopyasının değişikliklerini kaydeder.

Her türün komutu kurulu olmalıdır (`hg`, `svn`, `jj`); o olmadan, o türün çalışma kopyaları yalnızca hiç harf göstermez.

## Jujutsu ve git birlikte

`jj git init --colocate` ile oluşturulan bir Jujutsu deposu aynı zamanda bir git deposudur ve orada git eklentisinin harfleri görünür. Eklenti böyle bir depoyu git'e bırakır; *colocated_jj* ayarlıysa Jujutsu'nun harfi de git'inkinin soluna gösterilir.

## Ayarlar

`navigator.ini` içinde, `[plugin_vcs]` altında:

| Ayar | Ne yapar |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Her türü açar ya da kapatır (başta hepsi açık) |
| `colocated_jj` | Aynı zamanda git'in olan bir depoda Jujutsu'nun harfleri (başta kapalı) |
| `show_ignored` | Yok sayılan dosyaları `!` ile işaretler (başta kapalı: büyük çalışma kopyalarında daha yavaştır) |
