# Sudoku

Izgarayı, her satırda, her sütunda ve her 3 × 3 kutuda 1'den 9'a kadar rakamların her biri birer kez yer alacak
şekilde doldurun. `≡ > Oyunlar > Sudoku` öğesini seçin. Her bulmaca yeniden üretilir ve tam olarak bir çözümü vardır.

## Oynamak

| Tuş | Ne yapar |
|---|---|
| Ok tuşları | İmleci taşır (bir kenarı geçince karşı taraftan devam eder) |
| `1`–`9` | Rakamı girer; aynı rakam bir daha girilirse siler |
| `Del`, `Backspace`, `0` | Hücreyi temizler |
| `Ins`, `P` | Kurşun kalem kipini açar ya da kapatır: rakamlar o zaman not olarak girilir |
| `Alt+1`–`Alt+9` | Bir not, iki kipte de |
| `F3` | Bir ipucu |
| `F6` | Denetle |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Geri al / Yinele |
| `F2` | Yeni bulmaca |
| `F4` | En iyi süreler |
| `F5` | Ayarlar |
| `Esc` | Pencereyi kapatır |

Tıklama bir hücreyi seçer. Bulmacanın kendi rakamları kalındır ve değiştirilemez. Satırında, sütununda ya da
kutusunda başka bir rakamla çakışan rakam kırmızı gösterilir; imlecin üzerindeki rakamı içeren her hücre de
işaretlenir.

**Notlar**: bir hücredeki küçük rakamlar (en fazla üçü gösterilir; ızgaranın altındaki satır imlecin bulunduğu
hücrenin bütün notlarını listeler). Bir rakam girildiğinde o rakam çevresindeki notlardan çıkarılır.

**İpucu** bir hücreyi doldurur ve nedenini söyler: o hücreye uyan tek rakam ya da bir rakam için satırında,
sütununda veya kutusunda kalan tek yer. **Denetle** yanlış girilmiş hücreleri bir sonraki hamlenize kadar işaretler.

## Bir bulmacaya geri dönmek

Bulmaca bitmeden pencereyi kapatır ya da Navigator'dan çıkarsanız, Sudoku'yu bir sonraki açışınızda bulmaca onu
bıraktığınız gibi (notları, süresi, her şeyiyle) geri gelir. `F2` ise onun yerine yenisini başlatır.

## En iyi süreler

Her zorluk düzeyi için en iyi on süre saklanır. İpucuyla çözülen bir bulmaca sıralamaya girmez.

## Ayarlar

| Zorluk | Çözmek ne gerektirir |
|---|---|
| Kolay | Yalnızca tek bir rakamın sığdığı hücreler; en az 36 rakam verilir |
| Orta | Ayrıca satırda, sütunda ya da kutuda tek yeri kalan rakamlar |
| Zor | Bundan fazlası: çiftler, zincirler ya da bir rakamı denemek |

*Tamam* yeni bir bulmaca oluşturur. Bu, `navigator.ini` dosyasında `[plugin_sudoku]` altında `difficulty` olarak
saklanır.
