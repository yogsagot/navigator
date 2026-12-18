# E-post

Plugin mail avab e-posti faile samamoodi, nagu Navigator avab zip-faili: `Enter` failil `.eml` (üks kiri) või `.mbox` (paljude kirjadega postkast) läheb selle sisse. Vaadake seal olevat klahviga `F3` ja kopeerige manuseid teisele paneelile klahviga `F5`. Sees ei saa midagi muuta.

## Mis on sees

`.mbox` sisaldab iga kirja jaoks ühte kataloogi, mis on nummerdatud kirjade failis paiknemise järjekorras ning kannab kuupäeva ja teemat: `12 2026-12-01 Novembri arve`. `.eml` sisaldab samu faile otse.

| Fail | Mis see on |
|---|---|
| `message.txt` | Kellelt ja kellele kiri on, kuupäev ja teema, seejärel kirja tekst |
| `message.html` | Kirja HTML-versioon, kui see on olemas (`F3` näitab seda vormindatuna) |
| `message.eml` | Kiri nii, nagu see failis on, koos kõigi päistega |
| Iga manus | Oma nime all. Kaks sama nimega manust nummerdatakse (`data (2).csv`); nimeta manuse nimi on `attachment-N` |
| Edasi saadetud kiri | Failina `Subject.eml`, mille sisse `Enter` omakorda läheb |

## Muud e-posti failid

E-posti fail, millel pole ühtki neist laienditest (Thunderbirdi `Inbox`, Maildiri üksik fail), avatakse, kui vajutada sellel `Ctrl+PgDn` (`Fail > Arhiiv > Ava arhiiv`).

Suur postkast loetakse avamisel üks kord läbi, edenemiskasti all, mille `Esc` peatab.

## Seaded

`[plugin_mail] enter_opens_mail` failis `navigator.ini` (alguses sees): kui see on väljas, avab `Enter` faili `.eml` või `.mbox` nagu iga teise faili, teie e-postiprogrammis; `Ctrl+PgDn` läheb ikka sisse. Muudatus jõustub järgmisel käivitamisel.
