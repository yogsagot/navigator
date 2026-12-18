# On beş bulmacası

Kayan karo bulmacası: bir boşluğu olan bir karenin içindeki numaralı karolar, 1 sol üstte ve boşluk sağ altta
olacak şekilde kaydırılarak yeniden sıraya dizilir. `≡ > Oyunlar > On beş bulmacası` öğesini seçin.

## Oynamak

- Bir ok tuşu, boşluğun yanındaki karoyu boşluğa kaydırır: `Left`, boşluğun sağındaki karoyu sola taşır.
- Boşluğun satırında ya da sütunundaki herhangi bir karoya tıklamak, onu ve onunla boşluk arasındaki karoları
  birer yer kaydırır.
- Zaten yerinde olan bir karo başka bir renkte çizilir.

Hamleler ve süre tahtanın üstünde gösterilir. Saat ilk hamleyle başlar ve siz başka bir penceredeyken durur. Her
karıştırma çözülebilir.

| Tuş | Ne yapar |
|---|---|
| `F2` | Yeni bir oyun |
| `F4` | En iyi puanlar |
| `F5` | Ayarlar |
| `Esc` | Pencereyi kapatır |

Bunların hepsi pencerenin *Oyun* menüsünde ve sağ tık menüsünde de bulunur.

## En iyi puanlar

Her tahta boyutu için en iyi on oyun saklanır: önce en az hamleli olanlar, süreleri yanlarında. Listeye girecek
kadar iyi bir oyun adınızı sorar.

## Ayarlar

Tahtanın boyutu: 3 × 3 (sekiz karo), 4 × 4 (klasik on beş), 5 × 5 ya da 6 × 6. *Tamam* bu boyutta yeni bir oyun
başlatır. Boyut `navigator.ini` dosyasında `[plugin_fifteen]` altında `size` olarak saklanır.
