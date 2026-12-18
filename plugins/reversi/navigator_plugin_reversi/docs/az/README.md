# Reversi

İki tərəf, tünd və işıqlı üçün stolüstü oyun. Kompüterə qarşı və ya eyni klaviaturada başqa bir nəfərə qarşı oynayın.
`≡ > Oyunlar > Reversi` seçin.

## Qaydalar

Hər gediş boş xanaya sizin rənginizdə bir daş qoyur ki, o, qarşı tərəfin daşlarından ibarət düz xətti (üfüqi, şaquli
və ya diaqonal) özü ilə sizin başqa bir daşınız arasında sıxışdırsın. Sıxışdırılan hər daş çevrilib sizin rənginizə
keçir. İlk tünd gedir. Gedişi olmayan tərəf ötürür; heç bir tərəf gediş edə bilməyəndə oyun bitir və daşı çox olan
tərəf qalib gəlir.

## Oynamaq

Gediş edə biləcəyiniz xanalar kiçik nöqtə ilə işarələnir.

| Düymə | Nə edir |
|---|---|
| Oxlar | Kursoru apar |
| `Enter`, `Space` | Kursorun xanasında oyna |
| `Ctrl+Z`, `Alt+Backspace` | Geri al: kompüterə qarşı, sonuncu gedişinizə qədər |
| `F2` | Yeni oyun |
| `F4` | Kompüterə qarşı rekordunuz |
| `F5` | Qur |
| `Esc` | Pəncərəni bağla |

Xanaya klik orada oynayır. Hər tərəfin daşları lövhənin üstündə sayılır. Lövhənin altında pəncərə gedişin kimdə
olduğunu, kompüterin hansı xanada oynadığını, tərəfin nə vaxt ötürdüyünü və kimin qalib gəldiyini bildirir. Kompüterin
sonuncu gedişi başqa rəngin üstündə göstərilir.

## Rekord

Kompüterə qarşı qazandığınız, uduzduğunuz və heç-heçə etdiyiniz oyunlar hər güc üçün ayrıca saxlanılır.

## Qur

| Seçim | Nə edir |
|---|---|
| Rəqib | Kompüter və ya başqa bir nəfər (klaviaturada növbə ilə oynayırsınız) |
| Güc | Asan (bir gediş irəlini görür və həmişə düz deyil), Normal (üç gediş irəli), Güclü (hər gedişə bir saniyəyə qədər düşünür, bacardığı qədər irəlini görür) |
| Siz oynayırsınız | İlk gedən Tünd və ya İşıqlı |

OK yeni oyun başladır. Seçimlər `navigator.ini`-də `[plugin_reversi]` altında saxlanılır.
