# Pasts

Pasta spraudnis atver pasta failus tāpat, kā Navigator atver zip: `Enter` uz `.eml` (viena vēstule) vai `.mbox`
(pastkaste ar daudzām vēstulēm) ieiet tajā. To, kas tur ir, skatiet ar `F3`, un pielikumus kopējiet uz otru paneli ar
`F5`. Iekšā neko nevar mainīt.

## Kas ir iekšā

`.mbox` iekšā ir pa vienai direktorijai katrai vēstulei, numurētai tādā secībā, kādā vēstules ir failā, ar datumu un
tēmu: `12 2026-12-01 Rēķins par novembri`. `.eml` iekšā tie paši faili ir tieši.

| Fails | Kas tas ir |
|---|---|
| `message.txt` | No kā un kam, datums un tēma, tad vēstules teksts |
| `message.html` | Vēstules HTML versija, ja tai tāda ir (`F3` to rāda salikti) |
| `message.eml` | Vēstule tāda, kāda tā ir failā, ar visām galvenēm |
| Katrs pielikums | Ar savu nosaukumu. Divi pielikumi ar vienu nosaukumu tiek numurēti (`data (2).csv`); pielikumu bez nosaukuma sauc `attachment-N` |
| Pārsūtīta vēstule | Kā `Subject.eml`, kurā savukārt ieiet `Enter` |

## Citi pasta faili

Pasta failu bez kāda no šiem paplašinājumiem -- Thunderbird `Inbox`, atsevišķu Maildir failu -- atver ar `Ctrl+PgDn`
(`Fails > Arhīvs > Atvērt arhīvu`) uz tā.

Lielu pastkasti nolasa vienreiz, kad to atver; tikmēr redzams lodziņš, ko `Esc` aptur.

## Uzstādījumi

`[plugin_mail] enter_opens_mail` failā `navigator.ini` (sākumā ieslēgts): kad tas ir izslēgts, `Enter` uz `.eml` vai
`.mbox` atver to kā jebkuru citu failu, jūsu pasta programmā; `Ctrl+PgDn` joprojām ieiet tajā. Tas stājas spēkā nākamajā
palaišanas reizē.
