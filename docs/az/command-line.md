# Navigator-un işə salınması

Əmr `nav`-dır:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` və `RIGHT` iki panelin açıldığı qovluqlardır. Biri verilərsə, hər iki panel orada açılır; heç biri
verilməzsə, hər ikisi cari qovluqda açılır. Hər biri diskdən başqa yerin ünvanı ola bilər, məsələn `sftp://user@host/dir` və ya `trash:///`, yaxud [plaginin](plugins.md) əlavə etdiyi ünvan, məsələn `ftp://host/`;
bax:
[Diskdən başqa yerlər](drives.md).

Əmr sətrində verilən seçim yalnız həmin sessiya üçün qüvvədədir. O, [parametrlərdən](settings.md) üstündür və
heç vaxt onlara geri yazılmır.

## Fayllar və yerlər

| Seçim | Nə edir |
|---|---|
| `-e FILE`, `--edit FILE` | Faylı başlanğıcda [redaktorda](editor.md) açır. Daha çox fayl üçün bir neçə dəfə verin. Hələ mövcud olmayan ad saxlayanda yaradılır |
| `--config PATH` | Parametrləri `~/.config/navigator/navigator.ini`-dən başqa faylda oxuyur və saxlayır |
| `--database PATH` | Tarixçələri və əlfəcinləri `~/.local/state/navigator/navigator.db`-dən başqa faylda saxlayır |
| `--version` | Versiyanı və Navigator-un hansı nüsxəsinin quraşdırıldığını çap edir və çıxır |

`navigator.ini`-nin yanında duran fayllar -- [istifadəçi menyusu və fayl əlaqələri](user-menu.md), düymə
təyinatları, palitralar -- `--config` ilə köçmür: onlar `~/.config/navigator`-də qalır.

## Rənglər və simvollar

| Seçim | Nə edir |
|---|---|
| `--theme NAME` | Başqa rəng sxemindən istifadə edir |
| `--list-themes` | Rəng sxemlərinin adlarını çap edir və çıxır |
| `--palette dos` | Terminalın öz rəng sxemindən asılı olmayaraq hər rəngi DOS Navigator-un VGA kartının göstərdiyi kimi göstərir |
| `--palette terminal` | On altı rəngi terminalın öz rəng sxeminə buraxır |
| `--reprogram-palette` | Rəng başqa yolla verilə bilməyən terminal üçün Navigator işləyərkən terminalın on altı rəngini DOS-un rənglərinə təyin edir |
| `--colors DEPTH` | Terminalın göstərdiyi rənglərin sayı: `mono`, `8`, `16`, `256` və ya `truecolor`. `auto` `$COLORTERM` və `$TERM`-ə görə seçir |
| `--glyphs SET` | Terminal şriftinin hansı simvolları çəkdiyi: `ascii` çərçivələri `+` və `-` ilə çəkir, `unicode` qutular çəkir, `nerd` Nerd Font üçün hər fayl adının yanına nişan əlavə edir. `auto` təxmin edir |
| `--marks LOOK` | Seçim qutuları və radio düymələrinin görünüşü: `dos` `[X]` və `(•)`, `brackets` `[✓]` və `(●)`, `boxes` mötərizəsizdir |
| `--charset NAME` | UTF-8 olmayan terminalın simvol dəsti, məsələn `koi8-r`, `cp866` və ya `iso8859-2`. O olmasa, lokalın dəsti işlənir |
| `--graphics HOW` | Baxışın şəkli necə çəkməsi: `kitty`, `sixel` və ya baytlarını göstərmək üçün `none`. O olmasa, terminaldan soruşulur |
| `--no-dim-modal` | Dialoq pəncərəsinin arxasındakını solğun yox, tam rəngdə saxlayır; `--dim-modal` onu yenidən qoşur |

Mövzular haqqında daha çox [Düymələr və rənglər](customizing.md#rənglər) bölməsindədir.

## Dil və istiqamət

| Seçim | Nə edir |
|---|---|
| `--language CODE` | Başlıqların və mesajların dili, məsələn `lv`, `ru`, `ja` və ya `en`. O olmasa, parametrlərdəki *Dil* işlənir, o da olmasa `$LANG` |
| `--direction auto` | Dil sağdan sola yazılırsa (məsələn, ivrit və ya ərəb), ekranı güzgüləyir. Seçim olmasa, parametrlərdəki *Mətnin yönü* işlənir; o, bununla başlayır |
| `--direction rtl` | Dildən asılı olmayaraq ekranı güzgüləyir ki, sağdan sola oxunsun |
| `--direction ltr` | Ekranı heç vaxt güzgüləmir |
| `--bidi app` | Navigator sağdan sola mətni göndərməzdən əvvəl özü düzür. Seçim olmasa, terminal tanınır və düzgün üsul seçilir |
| `--bidi words` | Hər sağdan sola söz tərsinə göndərilir; kitty kimi onu yenidən çevirən terminal üçündür |

Eyni seçimlər parametrlərin [İnterfeys](settings.md#i̇nterfeys) səhifəsindədir.

## Nə isə səhv gedəndə

| Seçim | Nə edir |
|---|---|
| `--on-error dialog` | Gözlənilməz xəta təfsilatları ilə pəncərə göstərir və davam edə bilərsiniz |
| `--on-error crash` | Gözlənilməz xəta Navigator-u bağlayır və təfsilatlarını çap edir |

İstənilən halda xəta verilənlər bazasının yanındakı `errors.log`-a əlavə olunur: `~/.local/state/navigator`-də
və ya `--database`-in göstərdiyi qovluqda. Parametrlərin [Sistem](settings.md#sistem) səhifəsində eyni seçim var.

## Navigator-un içində

Navigator-un öz əmr sətrində `nav` yazmaq ikinci nüsxə başlatmır: Navigator-un artıq işlədiyini və `Ctrl+O`-nun
ona qaytardığını bildirir.
