# Cron

Cron plagini bu kompüterdə cədvəl üzrə işləyən hər şeyi bir pəncərədə göstərir: öz crontab-ınızı, sistemin
crontab-larını (`/etc/crontab` və `/etc/cron.d`) və systemd-nin taymerlərini, həm sistemin, həm də öz
taymerlərinizi.

## Pəncərə

`Utilitlər > Plaginlər > Cron tapşırıqları və taymerlər...` onu açır. Hər sətir bir tapşırıq və ya taymerdir; ən
tez işə düşəcək olan birinci gəlir:

| Sütun | Nə göstərir |
|---|---|
| *Növbəti* | Növbəti dəfə nə vaxt işləyəcəyi, cədvəldən hesablanmış (taymer üçün systemd-nin dediyi kimi); açılışda işləyən tapşırıq üçün `@reboot` |
| *Cədvəl* | Cron cədvəli (`*/15 * * * *`, `@daily`) və ya *taymer* |
| *İstifadəçi* | Kimin adından işləyir |
| *Mənbə* | Sizinkilər üçün `crontab`, sistem faylının adı və ya taymerin unit-i (öz taymerləriniz üçün *(sizin)*) |
| *Əmr* | Nə işləyir, və ya taymerin başlatdığı xidmət |

Sətrin alət ipucu taymerin sonuncu dəfə nə vaxt işlədiyini və tapşırığın hansı faylın hansı sətrində olduğunu deyir.
Öz cədvəli üzrə bir daha işləməyəcək tapşırıq solğun göstərilir. `Ctrl+R` hər şeyi yenidən oxuyur.

## Düymələr

| Düymə | Nə edir |
|---|---|
| `F4`, `Enter` | *Düzəlt*: crontab-ınız və ya tapşırığın olduğu sistem faylı, Navigator-un redaktorunda |
| `Ins` | *Yeni*: crontab-ınız redaktorda, tapşırığın necə yazıldığını göstərən bir sətirlə |
| `F3` | *Jurnal*: taymerin xidmətinin jurnalı, baxışda izlənir (cron tapşırıqlarının çıxışını sistem jurnalına yazır və ya poçtla göndərir) |
| `F5` | *İndi icra et*: taymerin xidməti dərhal başladılır; cron tapşırığının əmri oxuyub icra etməyiniz üçün əmr sətrinə qoyulur |

## Crontab-ınızı redaktə etmək

Öz tapşırıqlarınızdan birinin üzərində `F4` (və ya `Ins`) crontab-ınızı redaktorda açır. Onu saxladıqda (`F2`)
`crontab` ilə quraşdırılır və pəncərə onu yenidən oxuyur. Cron onu qəbul etməsə -- cədvəldə səhv olduqda --, cron-un
dedikləri göstərilir və heç nə dəyişmir: sətri düzəldin və yenidən saxlayın.

Sistemin crontab-ları olduğu kimi açılır; onları saxlamaq root tələb edir, redaktor da bunu təklif edir (*Root
kimi*). Taymer systemd unit-idir: onu `Utilitlər > Plaginlər > Xidmətlər` bölməsində (`F4`) redaktə edin.
