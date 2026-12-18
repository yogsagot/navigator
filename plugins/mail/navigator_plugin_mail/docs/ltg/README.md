# Posts

Posta spraudnis attaisa posta failus taipat, kai Navigator attaisa zip: `Enter` iz `.eml` (vīna gromota) voi `.mbox`
(posta kaste ar daudzom gromotom) īt tymā īšā. Tū, kas tur ir, skotit ar `F3`, i pīlykumus kopejit iz ūtru paneli ar
`F5`. Īškā nikuo navar maineit.

## Kas ir īškā

`.mbox` īškā ir pa vīnai direktorejai kotrai gromotai, numerātai taidā kuorteibā, kaidā gromotys ir failā, ar datumu
i temu: `12 2026-12-01 Rēkins par novembri`. `.eml` īškā tī poši faili ir tīši.

| Fails | Kas tys ir |
|---|---|
| `message.txt` | Nu kuo i kam, datums i tema, tod gromotys teksts |
| `message.html` | Gromotys HTML versija, jo tai taida ir (`F3` jū ruoda izkuortuotu) |
| `message.eml` | Gromota taida, kaida tei ir failā, ar vysom golvinem |
| Kotrs pīlykums | Ar sovu nūsaukumu. Divi pīlykumi ar vīnu nūsaukumu teik numerāti (`data (2).csv`); pīlykumu bez nūsaukuma sauc `attachment-N` |
| Puorsyuteita gromota | Kai `Subject.eml`, kurā sovukuort īt `Enter` |

## Cyti posta faili

Posta failu bez kaida nu itūs paplašinuojumu -- Thunderbird `Inbox`, atseviškū Maildir failu -- attaisa ar `Ctrl+PgDn`
(`Fails > Arhivs > Attaiseit arhivu`) iz tuo.

Lelu posta kasti nūlosa vīnreiz, kod jū attaisa; tymā laikā redzams lūgs, kū `Esc` apstuodoj.

## Īstatejumi

`[plugin_mail] enter_opens_mail` failā `navigator.ini` (suokumā īslāgts): kod tys ir izslāgts, `Enter` iz `.eml` voi
`.mbox` attaisa jū kai jebkuru cytu failu, jiusu posta programmā; `Ctrl+PgDn` vīnolga īt tymā īšā. Tys stuoj spākā ar
nuokamū palaišonu.
