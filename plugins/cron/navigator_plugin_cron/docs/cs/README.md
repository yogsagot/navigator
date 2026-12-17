# Cron

Zásuvný modul cron zobrazí v jednom okně vše, co na tomto počítači běží podle plánu: váš vlastní crontab, systémové
crontaby (`/etc/crontab` a `/etc/cron.d`) a časovače systemd, systémové i vaše vlastní.

## Okno

`Nástroje > Zásuvné moduly > Úlohy cronu a časovače...` jej otevře. Každý řádek je úloha nebo časovač, ten, který
poběží nejdříve, je první:

| Sloupec | Co zobrazuje |
|---|---|
| *Další* | Kdy poběží příště, vypočteno z plánu (u časovače podle toho, co říká systemd); `@reboot` u úlohy, která běží při startu systému |
| *Plán* | Plán cronu (`*/15 * * * *`, `@daily`), nebo *časovač* |
| *Uživatel* | Pod kým běží |
| *Zdroj* | `crontab` u vašich, název systémového souboru, nebo jednotka časovače (*(váš)* u vašich vlastních) |
| *Příkaz* | Co se spouští, nebo služba, kterou časovač spouští |

Bublinová nápověda řádku řekne, kdy časovač naposledy běžel a na kterém řádku kterého souboru úloha je. Úloha, která
podle svého plánu už znovu nepoběží, je ztlumená. `Ctrl+R` vše znovu načte.

## Klávesy

| Klávesa | Co dělá |
|---|---|
| `F4`, `Enter` | *Editovat*: váš crontab, nebo systémový soubor, ve kterém úloha je, v editoru Navigatoru |
| `Ins` | *Nový*: váš crontab v editoru, s řádkem, který říká, jak se úloha zapisuje |
| `F3` | *Záznam*: žurnál služby časovače, sledovaný v prohlížeči (cron zapisuje výstup svých úloh do systémového protokolu, nebo jej posílá poštou) |
| `F5` | *Spustit nyní*: služba časovače se spustí hned; příkaz úlohy cronu se vloží na příkazový řádek, abyste si jej přečetli a spustili |

## Úprava vašeho crontabu

`F4` na jedné z vašich úloh (nebo `Ins`) otevře váš crontab v editoru. Když jej uložíte (`F2`), nainstaluje se
příkazem `crontab` a okno jej znovu načte. Pokud jej cron odmítne -- chyba v plánu --, zobrazí se, co cron řekl, a nic
se nezmění: opravte řádek a uložte znovu.

Systémové crontaby se otevřou tak, jak jsou; jejich uložení vyžaduje roota, což editor nabídne (*Jako root*). Časovač
je jednotka systemd: upravte jej v `Nástroje > Zásuvné moduly > Služby` (`F4`).
