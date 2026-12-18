# Yılan

Bir yılanı alanın içinde yemine doğru yönlendirin. Her ısırık onu bir birim uzatır ve puan kazandırır; duvara ya da
kendine çarpmak oyunu bitirir. `≡ > Oyunlar > Yılan` öğesini seçin.

## Oynamak

Oyun ilk ok tuşunu bekler. Sonra yılan en son döndürüldüğü yönde gitmeyi sürdürür:

| Tuş | Ne yapar |
|---|---|
| Ok tuşları | Döner. Art arda iki hızlı dönüşün ikisi de tutulur, böylece dar bir U dönüşü yapılabilir; doğrudan geri dönmek yok sayılır |
| `Space`, `F3` | Dur ya da sürdür (bir ok tuşu da sürdürür) |
| `F2` | Yeni bir oyun |
| `F4` | En iyi puanlar |
| `F5` | Ayarlar |
| `Esc` | Pencereyi kapatır |

Başka bir pencereye geçtiğinizde oyun kendiliğinden durur. Puan, yılanın uzunluğu, hız ve şimdiye kadarki en iyi
puan alanın üstünde gösterilir. Bütün alanı doldurursanız kazanırsınız.

## Puanlama

Bir ısırık hız kadar puan kazandırır (1 ile 9 arası), duvarlar varken bunun iki katı: daha hızlı ve daha zor oyunlar
daha çok puan kazandırır.

## En iyi puanlar

En iyi on oyun, duvarlı ve duvarsız olanlar ayrı ayrı saklanır. Listeye girecek kadar iyi bir oyun adınızı sorar.

## Ayarlar

| Seçenek | Ne yapar |
|---|---|
| Hız | 1 (en yavaş) ile 9 arası |
| Duvarlar | Var, alanın kenarı oyunu bitirir. Yok, yılan karşı taraftan çıkar (ve yarı puan alır) |

*Tamam* yeni bir oyun başlatır. İkisi de `navigator.ini` dosyasında `[plugin_snake]` altında saklanır (`speed`,
`walls`).
