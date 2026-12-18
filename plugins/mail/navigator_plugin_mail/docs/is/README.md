# Póstur

Viðbótin mail opnar póstskrár á sama hátt og Navigator opnar zip: `Enter` á `.eml` (eitt skeyti) eða `.mbox`
(pósthólf með mörgum skeytum) fer inn í hana. Með `F3` sést það sem er inni, og með `F5` eru viðhengi afrituð yfir á
hitt spjaldið. Engu þar inni er hægt að breyta.

## Hvað er inni

`.mbox` geymir eina möppu fyrir hvert skeyti, tölusettar í þeirri röð sem skeytin eru í skránni, með dagsetningu og
efni: `12 2026-12-01 Reikningur fyrir nóvember`. `.eml` geymir sömu skrár beint.

| Skrá | Hvað hún er |
|---|---|
| `message.txt` | Frá hverjum og til hvers, dagsetningin og efnið, síðan texti skeytisins |
| `message.html` | HTML-útgáfa skeytisins, þegar hún er til (`F3` sýnir hana uppsetta) |
| `message.eml` | Skeytið eins og það er í skránni, með öllum hausum |
| Hvert viðhengi | Undir eigin nafni. Tvö viðhengi með sama nafni eru tölusett (`data (2).csv`); viðhengi án nafns kallast `attachment-N` |
| Áframsent skeyti | Sem `Subject.eml`, sem `Enter` fer svo líka inn í |

## Aðrar póstskrár

Póstskrá án einnar af þessum endingum – `Inbox` Thunderbird, stök skrá úr Maildir – er opnuð með `Ctrl+PgDn`
(`Skrá > Safnskrá > Opna safnskrá`) á henni.

Stórt pósthólf er lesið einu sinni þegar það er opnað, undir glugga sem `Esc` stöðvar.

## Stillingar

`[plugin_mail] enter_opens_mail` í `navigator.ini` (kveikt í fyrstu): þegar slökkt er á því opnar `Enter` á `.eml` eða
`.mbox` skrána eins og hverja aðra skrá, í póstforritinu þínu; `Ctrl+PgDn` fer samt inn í hana. Það tekur gildi við
næstu ræsingu.
