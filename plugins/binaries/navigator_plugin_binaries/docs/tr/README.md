# İkili dosyalar

İkili dosyalar eklentisi, bir çalıştırılabilir dosyanın ya da bir kitaplığın ne olduğunu gösterir. Böyle bir dosyada `F3` onu bir ağaç olarak açar, tıpkı `F3`'ün bir JSON dosyasının verisini gösterdiği gibi: bir dalı `Enter` ya da `Right` ile açın, `F7` ile arayın, bir değeri `Ctrl+Shift+C` ile kopyalayın. `Shift+F3` dosyanın baytlarına geçer, `Alt+F3` ise baştan baytları gösterir.

Bir dosya adından değil ilk baytlarından tanınır; bu yüzden uzantısı olmayan bir program da açılır:

| Tür | Nereden gelir |
|---|---|
| ELF | Linux, BSD'ler ve diğer Unix sistemlerinin çoğu: programlar, `.so` kitaplıkları, `.o` nesneleri, çekirdek modülleri |
| PE | Windows ve EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS ve iOS, birkaç mimariyi bir arada tutan evrensel dosyalar dahil |

## Ağaçta neler var

- **Dosya**: yol, boyut ve tür.
- **Başlık**: 32 ya da 64 bit, bayt sırası, işlemci, tür (program, kitaplık, nesne), giriş noktası. ELF için program yorumlayıcısı (dinamik bağlayıcı).
- **Program başlıkları**, **Bölümler** (ELF, PE), **Yükleme komutları** ve **Segmentler** (Mach-O): her parçanın dosyada ve bellekte nerede olduğu.
- **Dinamik** (ELF): gereken kitaplıklar, dosyanın kendi soname'i ve çalışma yolları.
- **Gereken kitaplıklar**: yüklediği her kitaplık ve bu bilgisayarda nerede bulunacağı ya da *bulunamadı*. ELF için bu, dinamik bağlayıcının yapacağı şeydir: çalışma yolları, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` ve varsayılan dizinler; yalnızca aynı işlemciye ve aynı bit genişliğine sahip bir kitaplık alınır. **Yüklenen tüm kitaplıklar**, `ldd`'nin yaptığı gibi kitaplıkların kendi gereksinimlerini de izler, hiçbir şey çalıştırmadan. Bir Windows dosyası için yalnızca dosyanın kendi dizinine bakılır.
- **Semboller**, **Dinamik semboller** (ELF, Mach-O), **İçe aktarılanlar** ve **Dışa aktarılanlar** (PE): her ad, türü ve adresi, ya da onu başka bir kitaplık sağlıyorsa *tanımsız*.
- **Dizgiler**: dosyadaki okunabilir metin dizileri, `strings`'in bulduğu gibi, her biri kendi konumunun altında.
- **Sorunlar**: dosya hasarlı ya da yarıda kesilmişse okunamayanlar. Okunabilenler yine de gösterilir.

Büyük bir dosya, `Esc` ile iptal edilebilen bir *Dosya okunuyor* kutusu altında okunur. Yalnızca diskteki dosyalar bu şekilde okunur; başka bir sürücüde `F3` baytları gösterir.

Bir panelin sağ tık menüsünde (*Eklentiler* altında), çalıştırılabilir bir dosyada ya da bir kitaplıkta *İkili dosya bilgisi* bulunur; bu, `F3` baytları gösterecek şekilde ayarlanmış olsa bile ağacı açar.

## Ayarlar

`Seçenekler > Ayarlar > İkili dosyalar`:

| Ayar | Ne yapar |
|---|---|
| *F3 çalıştırılabilir dosyanın bilgisini açar* | Kapalıyken `F3` bir ikili dosyanın baytlarını, her dosyada olduğu gibi gösterir; sağ tık menüsü (*Eklentiler* altında) yine ağacı açar |
| *En kısa dizgi* | Bir dizgi sayılan art arda en az karakter sayısı (başlangıçta 6) |
| *Listelenen en çok dizgi* | Ağacın tuttuğu en fazla dizgi sayısı (başlangıçta 50000); 0 hiçbirini listelemez ve daha hızlı okur |
