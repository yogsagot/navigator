# Çalar

Çalar eklentisi siz çalışırken arka planda müzik çalar: bir panelde şarkıları ya da dizinlerin tamamını seçip çalın,
küçük bir pencere de kuyruğu gösterir. [mpv](https://mpv.io) kullanır ve bunun kurulu olması gerekir (`mpv` paketi);
o olmadan komutlar soluk görünür ve bunu belirtir.

## Çalma

`Araçlar > Eklentiler > Çalma kuyruğu` ya da bir ses dosyasının veya dizinin sağ tık menüsü (*Eklentiler* altında):

| Komut | Ne yapar |
|---|---|
| *Seçileni çal* | Seçili dosyaları (ya da imlecin üzerindekini) kuyruktakilerin yerine hemen çalar |
| *Kuyruğa ekle* | Bunları kuyruktakilerin ardına ekler; hiçbir şey çalmıyorsa bunları çalar |
| *Çaları göster* | Kuyruğun penceresini açar |
| *Durdur* | Çalmayı durdurur ve kuyruğu boşaltır |

Bir dizin içindeki her şeyle birlikte bütün olarak çalınır. Çalma listeleri (`.m3u`, `.pls`, `.cue`) oldukları
liste olarak çalınır.

## Çalar penceresi

Pencere neyin çaldığını, ne kadar ilerlediğini, ses düzeyini ve kuyruğu gösterir (`▶` çalan parçayı işaretler).
Pencereyi kapatmak müziği çalmaya devam ettirir; *Çaları göster* onu yeniden açar. Tuşları:

| Tuş | Ne yapar |
|---|---|
| `Space` | Duraklatır ya da yeniden çalar |
| `Enter` | İmlecin üzerindeki parçayı çalar |
| `Ctrl+Right` / `Ctrl+Left` | Sonraki / önceki parça |
| `Right` / `Left` | İleri / geri sarar (5 saniye) |
| `Gray +` / `Gray -` | Sesi açar / kısar |
| `Ins` | Panelin seçimini kuyruğa ekler |
| `Del` | İmlecin üzerindeki parçayı kuyruktan kaldırır |

Aynıları pencerenin *Çalar* menüsünde de bulunur ve `Seçenekler > Yapılandırma > Tuş atamaları` içinde başka tuşlara
atanabilir.

## Navigator kapandığında

Müzik durur. `stop_on_exit` kapalıyken çalmaya devam eder ve bir sonraki Navigator aynı kuyruğu devralır.

## Ayarlar

`navigator.ini` içinde, `[plugin_player]` altında:

| Ayar | Ne yapar |
|---|---|
| `enter_plays` | Bir ses dosyasında `Enter`, `extensions.ini` dosyasının söylediği yerine onu çalar (başta kapalı) |
| `stop_on_exit` | Navigator kapanınca müzik durur (başta açık) |
| `mpv_options` | mpv'nin neyle başlatıldığı (başta `--no-video`: yalnızca ses) |
| `seek_seconds` | `Left` ve `Right` tuşlarının ne kadar sardığı (5) |
