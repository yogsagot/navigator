# İstifadəçi menyusu və fayl əlaqələri

## İstifadəçi menyusu

`F2` öz əmrlərinizin menyusunu açır. Navigator panelin qovluğunda və onun üstündəki hər qovluqda
`.navigator-menu.ini` adlı fayl axtarır; bu, *yerli* menyudur. O yoxdursa, *qlobal* menyudan, yəni Navigator-un
konfiqurasiya qovluğundakı `menu.ini`-dən istifadə edir.

![Navigator-la gələn istifadəçi menyusu: dörd əmr və beş alt menyu](shots/user-menu.svg)

Menyuda `F2` yerli və qlobal menyu arasında keçid edir, `F4` isə göstəriləni redaktorda açır.
*Seçimlər > Qlobal menyunun tərifi* və *Yerli menyunun tərifi* də onları redaktə edir.

### Menyunun yazılması

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` bəndi bildirir. Onun altındakı girintili sətirlər eyni bənd üçün əlavə əmrlərdir.
- `[Name]` alt menyunu, `[Name/Inner]` isə onun içindəki alt menyunu başladır.
- Yalnız `-` olan sətir ayırıcıdır.
- Hərfdən əvvəl `~` onu bəndin qaynar düyməsi edir. `F1`-dən `F12`-yə qədər və boşluqla başlayan başlıq həmin
  düymə ilə seçilir.

Bunlar aktiv paneldə kursorun altındakı faylı bildirir:

| Yazdığınız | Nəyə çevrilir |
|---|---|
| `!` | Genişlənməsiz ad |
| `.!` | Nöqtəsi ilə genişlənmə |
| `!.!` | Bütün ad |
| `!\` | Qovluq, sonunda `/` ilə |
| `!/` | Qovluq, sonuncu `/` olmadan |
| `!!` | Bir `!` |

`!` əvəzinə `$` ilə eyni yazılışlar digər paneldəki faylı bildirir, ona görə öz `$` simvolunuz üçün `$$` yazın.
`%1` aktiv panelin işarələnmiş adlarını siyahılayan fayldır, `%2` isə digər panelinkini.

`%3`-dən `%9`-a qədər bəndin işlədiyi zaman soruşulan sözlərdir. `<Title` sətri suala başlıq verir, `<=text` isə
başlanğıc üçün cavabı doldurur.

Adlar lazım olan yerdə shell üçün dırnaq içinə alınır, ona görə ətrafına dırnaq qoymayın. Əmrlər konsolun
shell-ində, sanki siz yazmısınız kimi işləyir.

## Fayl əlaqələri

Konfiqurasiya qovluğunda daha beş fayl hər növ faylın necə işlənəcəyini bildirir. Hər birində hər fayl maskası
üçün bölmə var.

| Fayl | Nəyi təyin edir | Haradan redaktə olunur |
|---|---|---|
| `extensions.ini` | Fayl üçün `Enter`-in nə işlətdiyini | *Seçimlər > Genişlənmə faylını redaktə et* |
| `viewers.ini` | Baxışın yerinə `F3`-ün nə işlətdiyini | *Seçimlər > Baxışlar* |
| `editors.ini` | Redaktorun yerinə `F4`-ün nə işlətdiyini | *Seçimlər > Redaktorlar* |
| `quickrun.ini` | `Ctrl+Shift+F1`-dən `Ctrl+Shift+F10`-a qədər nə işlətdiyini | *Seçimlər > Tez işə salma faylını redaktə et* |
| `highlight.ini` | Redaktorun və baxışın faylı necə rənglədiyini və redaktorun onun üçün seçimlərini | *Seçimlər > Vurğulama faylını redaktə et* |

`Alt+F3` həmişə Navigator-un öz baxışından istifadə edir. `F4` Navigator-un redaktorundan istifadə edərkən `Alt+F4`
`editors.ini`-dəki proqramdan istifadə edir, və ya əksinə; bax: [redaktor](editor.md#faylı-açmaq). Hər fayl
Navigator ilk dəfə başlayanda nümunələrlə yazılır. `highlight.ini` [Sintaksis
vurğulaması](editor.md#sintaksis-rənglənməsi) bölməsində təsvir olunub.
