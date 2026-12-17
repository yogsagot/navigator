# Cron

Cron-viðbótin sýnir í einum glugga allt sem keyrir samkvæmt tímaáætlun á þessari tölvu: þína eigin crontab, crontab-skrár kerfisins (`/etc/crontab` og `/etc/cron.d`) og tíma (timers) systemd, bæði kerfisins og þína eigin.

## Glugginn

`Tól > Viðbætur > Cron-verk og tímar...` opnar hann. Hver lína er verk eða tími, og það sem keyrir næst er efst:

| Dálkur | Hvað hann sýnir |
|---|---|
| *Næsta* | Hvenær það keyrir næst, reiknað út frá tímaáætluninni (fyrir tíma, eins og systemd segir); `@reboot` fyrir verk sem keyrir við ræsingu |
| *Tímaáætlun* | Tímaáætlun cron (`*/15 * * * *`, `@daily`), eða *tími* |
| *Notandi* | Sem hver það keyrir |
| *Frá* | `crontab` fyrir þín verk, heiti kerfisskrárinnar, eða eining tímans (*(þín)* fyrir þína eigin) |
| *Skipun* | Hvað keyrir, eða þjónustan sem tími ræsir |

Ábending línu segir hvenær tími keyrði síðast, og í hvaða línu hvaða skrár verk er. Verk sem keyrir ekki aftur samkvæmt tímaáætlun sinni er dauft. `Ctrl+R` les allt aftur.

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| `F4`, `Enter` | *Breyta*: þín crontab, eða kerfisskráin sem verkið er í, í ritli Navigator |
| `Ins` | *Nýr*: þín crontab í ritlinum, með línu sem segir hvernig verk er skrifað |
| `F3` | *Annáll*: dagbók þjónustu tíma, fylgt eftir í skoðaranum (cron skrifar úttak verka sinna í kerfisannálinn, eða sendir það í pósti) |
| `F5` | *Keyra núna*: þjónusta tíma ræst núna; skipun cron-verks sett á skipanalínuna svo þú getir lesið hana og keyrt |

## Að breyta þinni crontab

`F4` á einu af verkum þínum (eða `Ins`) opnar crontab þína í ritlinum. Þegar þú vistar hana (`F2`) er hún sett upp með `crontab` og glugginn les hana aftur. Ef cron hafnar henni -- villa í tímaáætlun -- er sýnt hvað cron sagði og ekkert breytist: lagaðu línuna og vistaðu aftur.

Crontab-skrár kerfisins opnast eins og þær eru; til að vista þær þarf root, sem ritillinn býður (*Sem root*). Tími er systemd-eining: breyttu honum í `Tól > Viðbætur > Þjónustur` (`F4`).
