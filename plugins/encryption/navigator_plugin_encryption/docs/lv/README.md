# Šifrēšana

*Fails > Kodēšana > Kriptogrāfija* šifrē un atšifrē failus ar GnuPG (`gpg`) vai `age`. Programma, kas nav
instalēta, ir pelēka.

![Logs Šifrēt failus: programma, paroles frāze vai saņēmēju atslēgas un divas opcijas](shots/encryption.svg)

*Šifrēt* darbojas ar atlasītajiem failiem un visu atlasītajās direktorijās esošo. Katrs fails tiek ierakstīts blakus
sev kā `NAME.gpg` vai `NAME.age`.

- *Programma* ir *GnuPG (gpg)* vai *age*.
- *Šifrēt ar*: *Paroles frāze*, kas ierakstīta divreiz, vai *Saņēmēju atslēgas*. Saņēmēji tiek atdalīti ar
  atstarpēm: gpg gadījumā atslēgu ID vai pirkstu nospiedumi, age gadījumā atslēgas vai atslēgu faili. *Atslēgas...*
  izvēlas no gpg atslēgām.
- *ASCII teksts* ieraksta šifrētos failus kā tekstu; gpg tos nosauc par `NAME.asc`.
- *Dzēst oriģinālus* izdzēš katru failu, tiklīdz tā šifrētā kopija ir ierakstīta.

*Atšifrēt* darbojas ar atlasītajiem šifrētajiem failiem vai zem kursora esošo un ieraksta katru atpakaļ blakus sev ar
nosaukumu bez galotnes. Paroles frāze tiek prasīta tikai tad, ja failam tā vajadzīga, un vienreiz visiem.
