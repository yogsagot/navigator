# Klondike pasyansı

Bir oyunçu üçün pasyans. `≡ > Oyunlar > Klondike pasyansı` seçin.

## Qaydalar

Dəstə yeddi sütuna paylanır, hər sütunun son kartı üzü yuxarı olur; qalanı ehtiyat dəstədir, yuxarı solda. Bütün 52
kartı yuxarı sağdakı dörd bazaya qaldırın: hər biri tuzla başlayır və bir mastda yuxarıya doğru krala qədər yığılır.

- Sütunlarda kart bir dərəcə yüksək olan digər rəngli kartın üstünə qoyulur (qara 8-in üstünə qırmızı 7). Belə
  yığılmış sıra birlikdə hərəkət edir.
- Boş sütun yalnız kralı qəbul edir (üstündə nə yığılıbsa onunla birlikdə).
- Sütunun üzü yuxarı kartları götürüləndə altındakı kart açılır.
- Ehtiyat dəstə yanındakı atılanlar dəstəsinə paylayır, hər dəfə bir kart və ya üç (Qur bölməsinə baxın); yalnız
  atılanlar dəstəsinin üst kartı oynana bilər. Ehtiyat dəstə boşalanda atılanları geri götürür və yenidən paylayır.

## Oynamaq

Siçanla: kartı üstündəki kartlarla birlikdə götürmək üçün ona klikləyin; onları qoymaq üçün bir dəstəyə klikləyin.
Ehtiyat dəstəyə klik kart çəkir. İkiqat klik kartı onun bazasına göndərir.

| Düymə | Nə edir |
|---|---|
| `Left`, `Right` | Kursoru dəstədən dəstəyə apar |
| `1`–`7` | Həmin sütuna keç |
| `Up`, `Down` | Sütunda götürüləcək kart (onunla birlikdə altındakılar da) |
| `Enter` | Götür və ya kursorun dəstəsinə qoy |
| `Esc` | Götürdüyünü geri qoy (heç nə götürülməyibsə: pəncərəni bağla) |
| `Space` | Ehtiyat dəstədən çək |
| `F`, `Ins` | Kursordakı kartı bazasına göndər |
| `Ctrl+Z`, `Alt+Backspace` | Geri al |
| `F3` | Qalanını oyna: bütün kartlar üzü yuxarı olanda qalan hər şey özü yuxarı qalxır |
| `F2` | Yeni paylama |
| `F4` | Nəticələr |
| `F5` | Qur |

Götürdüyünüz sarı rənglə göstərilir. Sütunun üzü aşağı kartları üstündə sayı yazılmış bir karta yığılır. Gedişlər və
vaxt masanın üstündə göstərilir; saat ilk gedişinizlə başlayır və siz başqa pəncərədə olduğunuz müddətdə dayanır.

## Rekord

Hər çəkmə üsulu üçün: oynanan və qazanılan paylamalar, ən sürətli qələbə və ən az gedişlə qələbə. Paylama onda bir
gediş etdiyiniz andan oynanmış sayılır.

## Qur

Hər dəfə bir kart və ya hər dəfə üç kart (daha çətin) çəkin. OK yenidən paylayır. O, `navigator.ini`-də
`[plugin_klondike]` altında `draw` kimi saxlanılır.
