# Cron

Cron spraudnis vīnā lūgā ruoda vysu, kas itymā datorā teik palaists piec grafika: jiusu pošu crontab, sistemys
crontab failus (`/etc/crontab` i `/etc/cron.d`) i systemd taimerus, kai sistemys, tai jiusu.

## Lūgs

`Reiki > Spraudni > Cron uzdavumi i taimeri...` jū attaisa. Kotra rinda ir uzdavums voi taimers, pyrmais tys, kurs
tiks palaists vysuotruok:

| Kolona | Kū jei ruoda |
|---|---|
| *Nuokamais* | Kod tys tiks palaists nuokamū reizi, aprēkinuots nu grafika (taimeram – kai soka systemd); `@reboot` uzdavumam, kurs teik palaists, palaižūt sistemu |
| *Grafiks* | Cron grafiks (`*/15 * * * *`, `@daily`) voi *taimers* |
| *Līt.* | Kai kurs lītuotuojs tys teik palaists |
| *Olūts* | `crontab` jiusu uzdavumim, sistemys faila nūsaukums voi taimera vīneiba (jiusu pošu – *(jiusu)*) |
| *Komanda* | Kas teik palaists, voi pakolpuojums, kū taimers palaiž |

Rindys padūms pasoka, kod taimers beja palaists pādējū reizi, i kurā faila kurā rindā ir uzdavums. Uzdavums, kurs piec
sova grafika vairs nabyus palaists, ir ruodeits bluovs. `Ctrl+R` puorlasa vysu.

## Tausteni

| Tausteņs | Kū tys dora |
|---|---|
| `F4`, `Enter` | *Lobuot*: jiusu crontab voi sistemys fails, kurā ir uzdavums, Navigator redaktorā |
| `Ins` | *Jauna*: jiusu crontab redaktorā ar rindu, kura pasoka, kai uzdavumu roksta |
| `F3` | *Žurnals*: taimera pakolpuojuma žurnals, kuram skotuojs seko (cron sovu uzdavumu izvadi roksta sistemys žurnalā voi syuta pa postu) |
| `F5` | *Palaist niu*: taimera pakolpuojums teik palaists niu; cron uzdavuma komanda teik īlykta komandrindā, kab jius jū izlasātu i palaistu |

## Jiusu crontab lobuošona

`F4` iz kaida nu jiusu uzdavumu (voi `Ins`) attaisa jiusu crontab redaktorā. Kod jius jū saglobojit (`F2`), tys teik
instalāts ar `crontab`, i lūgs jū puorlasa. Jo cron jū napījem – klaida grafikā –, teik paruodeits, kū cron pasaceja,
i nikas namainuos: izlobojit rindu i saglobojit vēlreiz.

Sistemys crontab faili attaiseas taidi, kaidi jī ir; jūs saglobuošonai vajag root, kū redaktors pīduovoj (*Kai root*).
Taimers ir systemd vīneiba: lobojit jū `Reiki > Spraudni > Pakolpuojumi` (`F4`).
