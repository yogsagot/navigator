# HTTP direktorejis

Spraudnis HTTP direktorejis attaisa panelī teikla servera direktorejis sarokstu: lopys, kurys Apache, nginx, lighttpd,
Caddy voi `python -m http.server` taisa nu direktorejis, pīvadumam, distributiva spūguli, byuvešonys servera
lejupīluodis voi kolegys kūplītuotū mapi. Jūs faili teik puorskaiteiti taipat kai direktorejis faili. `F3` apsver
vīnu, `F5` kopej failus iz ūtru paneli, a `Enter` īīt direktorejā.

## Attaiseišona

- `Reiki > Savīnuojumi > HTTP direktoreja...` voi *HTTP direktoreja...* daļā *Savīnuojumi* lūgā `Alt+F1`/`Alt+F2`:
  īrakstit adresi, pīvadumam, `https://mirror.example.org/pub/`.
- Komandrindā, palaižūt: `nav https://mirror.example.org/pub/`.

`Alt+H` (Atvīnuot) jū aiztaisa, taipat kai jebkuru savīnuojumu.

## Kas teik ruodeits

Nūsaukumi nuok nu lopys saišu: kotra saite iz kaut kū itymā direktorejā ir īraksts, a tei, kura beidzās ar `/`, ir
direktoreja. Saites iz cytom vītom, lopys kuortuošonys saites i juos vacuokuo direktoreja teik izlaistys. Laiks i
lelums ir taidi, kaidus ruoda lopa. Daudzi serveri lelumu nūapaļoj (`12K`), tuopēc paneļa lelumi var byut aptuveni;
apsaverūt voi kopejūt izmontoj servera precizū lelumu.

`F3` lelu failu losa pa daļom, ka servers tū atļaun, tuopēc lels fails attaisās uzreiz. Cytaiž fails vyspyrms teik
nūlaists vyss. Nikuo navar īrakstiet: kopiešona panelī, dzēšona, puorsaukšona i direktoreju taiseišona ir pelāki.

## Parolis

Serverim, kurs prosa paroli, adresē vajag lītuotuoja vuordu: `https://ann@files.example.org/private/`. Tod Navigator
vaicoj paroli, a *Saglobuot atslāgu saiškī* jū sagloboj dorbavērsmys atslāgu saiškī. Jei teik syuteita tikai itam
serverim i nateik nūdūta tuoļuok iz vītu, kurp servers puoradresej.

Vysam, kam vajag paroli, lītojit `https://` adresis: par `http://` parole īt našifrāta.
