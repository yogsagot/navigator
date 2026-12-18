# Reversi

İki taraf, koyu ve açık için bir tahta oyunu. Bilgisayara karşı ya da aynı klavyede başka bir kişiye karşı oynayın.
`≡ > Oyunlar > Reversi` öğesini seçin.

## Kurallar

Her hamle, boş bir kareye kendi renginizden bir taş koyar; öyle ki taş, kendisiyle sizin başka bir taşınız arasında
karşı tarafın taşlarından oluşan düz bir sırayı (yatay, dikey ya da çapraz) kıstırır. Kıstırılan her taş sizin
renginize döner. İlk hamleyi Koyu yapar. Hamlesi olmayan taraf pas geçer; iki taraf da hamle yapamadığında oyun biter
ve daha çok taşı olan taraf kazanır.

## Oynamak

Hamle yapabileceğiniz kareler küçük bir noktayla işaretlenir.

| Tuş | Ne yapar |
|---|---|
| Ok tuşları | İmleci taşır |
| `Enter`, `Space` | İmlecin bulunduğu kareye oynar |
| `Ctrl+Z`, `Alt+Backspace` | Geri al: bilgisayara karşı, son hamlenize kadar |
| `F2` | Yeni bir oyun |
| `F4` | Bilgisayara karşı rekorunuz |
| `F5` | Ayarlar |
| `Esc` | Pencereyi kapatır |

Bir kareye tıklamak oraya oynar. Her tarafın taşları tahtanın üstünde sayılır. Tahtanın altında pencere sıranın kimde
olduğunu, bilgisayarın hangi kareye oynadığını, bir tarafın ne zaman pas geçtiğini ve kimin kazandığını söyler.
Bilgisayarın son hamlesi farklı bir renk üzerinde gösterilir.

## Rekor

Bilgisayara karşı kazandığınız, kaybettiğiniz ve berabere kaldığınız oyunlar her güç için ayrı saklanır.

## Ayarlar

| Seçenek | Ne yapar |
|---|---|
| Rakip | Bilgisayar ya da Başka bir kişi (klavyede sırayla oynarsınız) |
| Güç | Kolay (bir hamle ileriye bakar ve her zaman doğru değildir), Normal (üç hamle ileri), Güçlü (hamle başına bir saniyeye kadar düşünür, ulaşabildiği kadar ileriye bakar) |
| Sizin renginiz | İlk hamleyi yapan Koyu ya da Açık |

*Tamam* yeni bir oyun başlatır. Bunlar `navigator.ini` dosyasında `[plugin_reversi]` altında saklanır.
