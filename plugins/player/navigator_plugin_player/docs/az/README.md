# Pleyer

player plagini siz işləyərkən arxa planda musiqi səsləndirir: paneldə mahnıları və ya bütöv qovluqları seçib çalın, kiçik pəncərə isə növbəni göstərir. O, quraşdırılmalı olan [mpv](https://mpv.io) proqramından istifadə edir (`mpv` paketi); onsuz əmrlər boz olur və bunu bildirir.

## Çalma

`Utilitlər > Plaginlər > Növbəni çal` və ya səs faylının ya da qovluğun sağ klik menyusu (*Plaginlər* altında):

| Əmr | Nə edir |
|---|---|
| *Seçiləni çal* | Seçilmiş faylları (və ya kursorun altındakını) dərhal, növbədə olanın yerinə çalır |
| *Növbəyə əlavə et* | Onları növbədəkilərin ardınca əlavə edir; heç nə çalmırsa, onları çalır |
| *Pleyeri göstər* | Növbənin pəncərəsini açır |
| *Dayandır* | Çalmanı dayandırır və növbəni boşaldır |

Qovluq bütövlükdə, içindəki hər şeylə çalınır. Pleylistlər (`.m3u`, `.pls`, `.cue`) özlərinin təsvir etdiyi siyahı kimi çalınır.

## Pleyer pəncərəsi

Pəncərə nəyin çaldığını, nə qədər irəlilədiyini, səs səviyyəsini və növbəni göstərir (`▶` çalan treki işarələyir). Onu bağlamaq musiqini dayandırmır; *Pleyeri göstər* onu yenidən açır. Düymələri:

| Düymə | Nə edir |
|---|---|
| `Space` | Fasilə və ya yenidən çal |
| `Enter` | Kursorun altındakı treki çal |
| `Ctrl+Right` / `Ctrl+Left` | Növbəti / əvvəlki trek |
| `Right` / `Left` | İrəli / geri keç (5 saniyə) |
| `Gray +` / `Gray -` | Səsi artır / azalt |
| `Ins` | Paneldə seçilənləri növbəyə əlavə et |
| `Del` | Kursorun altındakı treki növbədən çıxar |

Eyni əmrlər pəncərənin *Pleyer* menyusundadır və `Seçimlər > Konfiqurasiya > Düymə təyinatları` bölməsində başqa düymələrə təyin edilə bilər.

## Navigator bağlananda

Musiqi dayanır. `stop_on_exit` söndürülübsə, musiqi davam edir və növbəti Navigator eyni növbəni götürür.

## Parametrlər

`navigator.ini` faylında, `[plugin_player]` altında:

| Parametr | Nə edir |
|---|---|
| `enter_plays` | Səs faylında `Enter` onu `extensions.ini` faylının dediyinin yerinə çalır (əvvəlcə söndürülüb) |
| `stop_on_exit` | Navigator bağlananda musiqi dayanır (əvvəlcə yandırılıb) |
| `mpv_options` | mpv hansı seçimlərlə başladılır (əvvəlcə `--no-video`: yalnız səs) |
| `seek_seconds` | `Left` və `Right` nə qədər irəli/geri keçir (5) |
