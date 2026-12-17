# Cron

Zásuvný modul cron zobrazí v jednom okne všetko, čo sa na tomto počítači spúšťa podľa plánu: váš vlastný crontab,
systémové crontaby (`/etc/crontab` a `/etc/cron.d`) a časovače systemd, systémové aj vaše vlastné.

## Okno

Otvorí ho `Nástroje > Zásuvné moduly > Úlohy cronu a časovače...`. Každý riadok je úloha alebo časovač, ako prvý ten,
ktorý sa spustí najskôr:

| Stĺpec | Čo zobrazuje |
|---|---|
| *Ďalšie* | Kedy sa spustí nabudúce, vypočítané z plánu (pri časovači podľa systemd); `@reboot` pri úlohe, ktorá sa spúšťa pri štarte systému |
| *Plán* | Plán cronu (`*/15 * * * *`, `@daily`) alebo *časovač* |
| *Používateľ* | Pod kým sa spúšťa |
| *Zdroj* | `crontab` pri vašich, názov systémového súboru alebo jednotka časovača (*(váš)* pri vašich vlastných) |
| *Príkaz* | Čo sa spúšťa, alebo služba, ktorú časovač spúšťa |

Bublinový popis riadka hovorí, kedy sa časovač naposledy spustil a na ktorom riadku ktorého súboru je úloha. Úloha,
ktorá sa podľa svojho plánu už nespustí, je stlmená. `Ctrl+R` všetko znova načíta.

## Klávesy

| Kláves | Čo robí |
|---|---|
| `F4`, `Enter` | *Upraviť*: váš crontab alebo systémový súbor, v ktorom je úloha, v editore Navigatora |
| `Ins` | *Nová*: váš crontab v editore s riadkom, ktorý hovorí, ako sa úloha zapisuje |
| `F3` | *Záznam*: žurnál služby časovača, sledovaný v prehliadači (cron zapisuje výstup svojich úloh do systémového záznamu alebo ho posiela poštou) |
| `F5` | *Spustiť teraz*: služba časovača sa spustí hneď; príkaz úlohy cronu sa vloží do príkazového riadka, aby ste si ho prečítali a spustili |

## Úprava vášho crontabu

`F4` na jednej z vašich úloh (alebo `Ins`) otvorí váš crontab v editore. Keď ho uložíte (`F2`), nainštaluje sa
príkazom `crontab` a okno ho znova načíta. Ak ho cron odmietne -- chyba v pláne --, zobrazí sa, čo cron povedal, a
nič sa nezmení: opravte riadok a uložte znova.

Systémové crontaby sa otvoria tak, ako sú; ich uloženie vyžaduje root, ktorý editor ponúkne (*Ako root*). Časovač je
jednotka systemd: upravte ho v `Nástroje > Zásuvné moduly > Služby` (`F4`).
