# Dil serverləri

Dil serveri bir dili -- Python, C, Rust, Go, TypeScript və digərlərini -- başa düşən və mətn yazılarkən onda nəyin
səhv olduğunu deyən proqramdır. *Redaktor > Seçimlər > Dil serveri* açıq olanda redaktor mətni faylın növü üçün
serverdə açır, yazdıqlarınızı ona göndərir və server bildirdiyi yerləri altından xəttlə göstərir. *Sətir
nömrələri* açıq olanda nömrənin yanındakı işarə sətri göstərir: xəta, xəbərdarlıq və ya qeyd.

Server mətndəki adları da bilir: hər birinin harada təyin olunduğunu, harada işləndiyini və nə olduğunu.

| Düymə | Nə edir |
|---|---|
| `Alt+Down` | Növbəti problemə keçir, sonuncudan sonra birinciyə; mesajı yolüstü göstərilir |
| `Alt+Up` | Əvvəlkinə keçir |
| `F12` | Kursorun altındakı adın təyin olunduğu yerə keçir, başqa fayldadırsa onu açır -- layihədə (*projects* plagini) layihə pəncərəsinin sekmasında; bir neçə yer olarsa pəncərədə təklif olunur |
| `Shift+F12` | Kursorun altındakı adın işləndiyi hər yeri pəncərədə göstərir; ora keçmək üçün birini seçin |
| `Ctrl+Alt+Left` | Sonuncu `F12` və ya istinadın götürüldüyü yerə qayıdır; yenidən basanda əvvəlkinə |
| `Ctrl+Shift+I` | Server kursorun altındakı ad barədə nə deyir -- növü, sənədləşdirməsi -- yanında, növbəti düyməyə qədər |
| `Ctrl+Space` | Kursorda ola biləcək adlar, altında pəncərədə; yazmaq siyahını daraldır, `Enter` seçilmişi başlanmış adın yerinə qoyur. Tək ad dərhal qoyulur |
| `Ctrl+Shift+Space` | Kursorun içində olduğu çağırış: parametrləri, yazılmaqda olan ayrıca göstərilir |
| `Ctrl+Alt+L` | Mətni server kimi düzür: girintilər, boşluqlar, sətir sonları. Blok işarələnibsə, server bacararsa, yalnız onun sətirləri |
| `Shift+F6` | Kursorun altındakı adı adlandırır: yeni ad soruşur, sonra işləndiyi hər yerdə dəyişir |
| `Alt+Enter` | Server burada nə etməyi təklif edir -- kursorun altındakı problemi düzəltmək, importları səliqəyə salmaq -- pəncərədə; etmək üçün birini seçin |

Bunların dəyişdirdiyi şey redaktorda dəyişir, heç vaxt birbaşa diskdə yox: dəyişikliyin çatdığı açıq olmayan fayl
öz pəncərəsində açılır, mətn dəyişdirilir və saxlanılmamış qalır, ona görə ona baxıb saxlaya bilərsiniz -- ya da
orada geri qaytara bilərsiniz, hər fayl üçün bir addım. İmport tələb edən tamamlama onu da gətirir, eyni geri
qaytarma addımında.

Bəziləri yazdıqca özü gəlir: `.`-dən sonra adlar pəncərəsi açılır, `(`-dən sonra isə çağırışın parametrləri
kursorun yanında göstərilir və vergülləri yazdıqca birindən digərinə keçir -- hansı simvolların bunu etdiyini server
seçir.

Hamısı *Redaktor > Dil serveri* menyusunda və mətndə sağ klik ilə *Dil serveri alətləri* bəndində var; ora
həmçinin *Problemlər* (`Ctrl+Alt+P`) daxildir, o, hər problemi pəncərədə sadalayır ki, birini seçəsiniz. Siçanı
altından xətt çəkilmiş sözün üstündə saxlamaq da onun mesajını göstərir. `Ctrl+Shift+I` və `Ctrl+Shift+Space`
Navigator-ə yalnız kitty klaviatura protokolunu başa düşən terminalda çatır; başqa yerdə menyudan istifadə edin.

Seçim yeni redaktor üçün bağlıdır; *Seçimlər > Parametrlər > Dil serveri* içindəki *Dil serveri* onu hər biri
üçün açır. Hansı fayl üçün hansı serverin işləməsi `navigator.ini`-nin yanındakı `lsp.ini` faylındadır; onu
*Seçimlər > Dil serverləri faylını redaktə et* açır:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Hər bölmə [fayl maskasıdır](../panels.md#fayl-maskaları); fayla uyğun gələn ilk bölmə serveri seçir.
- `command` serverin əmr sətridir. Boş və ya `none` həmin fayllar üçün server olmaması deməkdir.
- `language` dilin serverlərin tanıdığı adıdır.
- `roots` layihənin yuxarı qovluğunu bildirən fayl və ya qovluqların adlarını göstərir, faylın qovluğundan yuxarıya
  doğru axtarılır. Server hər layihə üçün bir dəfə başladılır, onun bütün faylları tərəfindən bölüşülür və son
  faylı bağlandıqdan bir dəqiqə sonra dayandırılır.

Fayl ümumi serverləri sadalayır: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` və `jdtls`. Onlar Navigator-in hissəsi deyil: istədiklərinizi
quraşdırın. Quraşdırılmamış server fayl ondan ilk dəfə istəyəndə bir dəfə bildirilir. Serverdə yalnız diskdəki
fayllar açılır; uzaq sürücüdəki və ya arxivdəki fayl əvvəlki kimi redaktə olunur.
