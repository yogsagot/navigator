# Klondike solitaire

Tek kişilik kart oyunu. `≡ > Oyunlar > Klondike solitaire` öğesini seçin.

## Kurallar

Deste yedi sütuna dağıtılır, her sütunun son kartı yüzü açık olur; geri kalanı sol üstteki çekme destesidir. 52
kartın hepsini sağ üstteki dört temel yığına taşıyın: her biri bir As ile başlar ve aynı takımdan Papaz'a kadar
yükselir.

- Sütunlarda bir kart, bir değer büyük ve ters renkteki bir kartın üstüne konur (siyah bir 8'in üstüne kırmızı bir 7).
  Bu şekilde dizilmiş bir sıra birlikte taşınır.
- Boş bir sütuna yalnızca bir Papaz (üstüne dizilmiş kartlarla birlikte) konabilir.
- Bir sütunun yüzü açık kartları taşındığında altlarındaki kart açılır.
- Çekme destesi, yanındaki atık destesine kartları birer birer ya da üçer üçer dağıtır (bkz. Ayarlar); yalnızca atık
  destesinin en üstteki kartı oynanabilir. Çekme destesi boşaldığında atık destesini geri alır ve yeniden dağıtır.

## Oynamak

Fareyle: bir kartı üstündeki kartlarla birlikte almak için ona tıklayın; onları bırakmak için bir yığına tıklayın.
Çekme destesine tıklamak kart çeker. Çift tıklama bir kartı kendi temel yığınına gönderir.

| Tuş | Ne yapar |
|---|---|
| `Left`, `Right` | İmleci yığından yığına taşır |
| `1`–`7` | O sütuna gider |
| `Up`, `Down` | Bir sütunda, alınacak kartı (ve onunla birlikte altındakileri) seçer |
| `Enter` | Alır ya da imlecin bulunduğu yığına bırakır |
| `Esc` | Aldığınızı geri koyar (hiçbir şey alınmamışsa: pencereyi kapatır) |
| `Space` | Çekme destesinden kart çeker |
| `F`, `Ins` | İmleçteki kartı kendi temel yığınına gönderir |
| `Ctrl+Z`, `Alt+Backspace` | Geri al |
| `F3` | Kalanı oyna: bütün kartlar yüzü açık olduğunda, kalan her şey kendiliğinden temel yığınlara çıkar |
| `F2` | Yeni dağıtım |
| `F4` | Sonuçlar |
| `F5` | Ayar |

Aldığınız kartlar sarı renkte gösterilir. Bir sütunun yüzü kapalı kartları, üzerinde sayıları yazan tek bir karta
katlanır. Hamleler ve süre masanın üstünde gösterilir; saat ilk hamlenizle başlar ve siz başka bir penceredeyken
durur.

## Rekor

Her çekiş biçimi için: oynanan ve kazanılan dağıtımlar, en hızlı kazanç ve en az hamleyle kazanç. Bir dağıtımda bir
hamle yaptığınız anda o dağıtım oynanmış sayılır.

## Ayarlar

Çekiş: tek seferde bir kart ya da tek seferde üç kart (daha zor). *Tamam* yeniden dağıtır. Bu, `navigator.ini`
dosyasında `[plugin_klondike]` altında `draw` olarak saklanır.
