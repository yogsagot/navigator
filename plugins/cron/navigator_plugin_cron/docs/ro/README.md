# Cron

Pluginul cron arată într-o singură fereastră tot ce rulează după un program pe acest calculator: propriul dvs. crontab,
crontab-urile sistemului (`/etc/crontab` și `/etc/cron.d`) și temporizatoarele systemd, ale sistemului și ale dvs.

## Fereastra

`Utilitare > Pluginuri > Joburi cron și temporizatoare...` o deschide. Fiecare rând este un job sau un temporizator, cel
care rulează primul fiind sus:

| Coloană | Ce arată |
|---|---|
| *Următoarea* | Când rulează data viitoare, calculat din program (pentru un temporizator, așa cum spune systemd); `@reboot` pentru un job care rulează la pornire |
| *Program* | Programul cron (`*/15 * * * *`, `@daily`) sau *temporizator* |
| *Utilizator* | Ca cine rulează |
| *Sursă* | `crontab` pentru ale dvs., numele fișierului de sistem sau unitatea temporizatorului (*(al dvs.)* pentru cele proprii) |
| *Comandă* | Ce rulează sau serviciul pe care îl pornește un temporizator |

Indiciul unui rând spune când a rulat ultima dată un temporizator și pe ce linie din ce fișier se află un job. Un job
care nu va mai rula după programul său este estompat. `Ctrl+R` citește totul din nou.

## Taste

| Tastă | Ce face |
|---|---|
| `F4`, `Enter` | *Editare*: crontab-ul dvs. sau fișierul de sistem în care se află jobul, în editorul lui Navigator |
| `Ins` | *Nou*: crontab-ul dvs. în editor, cu o linie care spune cum se scrie un job |
| `F3` | *Jurnal*: jurnalul serviciului unui temporizator, urmărit în vizualizator (cron scrie ieșirea joburilor sale în jurnalul sistemului sau o trimite prin e-mail) |
| `F5` | *Rulare acum*: serviciul unui temporizator pornit acum; comanda unui job cron pusă pe linia de comandă, ca s-o citiți și s-o rulați |

## Editarea crontab-ului dvs.

`F4` pe unul dintre joburile dvs. (sau `Ins`) deschide crontab-ul dvs. în editor. Când îl salvați (`F2`), este instalat
cu `crontab`, iar fereastra îl citește din nou. Dacă cron îl refuză -- o greșeală într-un program -- se arată ce a spus
cron și nu se schimbă nimic: corectați linia și salvați din nou.

Crontab-urile sistemului se deschid așa cum sunt; salvarea lor necesită root, pe care editorul îl oferă (*Ca root*). Un
temporizator este o unitate systemd: editați-l în `Utilitare > Pluginuri > Servicii` (`F4`).
