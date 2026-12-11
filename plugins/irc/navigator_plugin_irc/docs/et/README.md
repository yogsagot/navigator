# IRC klient

![IRC-võrgu aken: kaart selle olekule, igale kanalile ja igale privaatvestlusele, kanali read koos liikmetega kõrval ja rida, kuhu kirjutada](shots/irc-channel.svg)

IRC klient räägib IRC-d nagu mIRC: aken iga võrgu jaoks, kaardiga võrgu olekule ning igale kanalile ja igale
privaatvestlusele. Kanali liikmed on loetletud selle ridade kõrval ning see, mis allolevale reale kirjutatakse,
öeldakse näidatud kaardil või täidetakse, kui see on `/command`. *Tööriistad > Pluginad > IRC klient* sisaldab:

| Kirje | Mida teeb |
|---|---|
| *Ühenda...* | Salvestatud võrk või sisestatud server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) koos hüüdnimega, mida kasutada |
| *Võrgud...* | Salvestatud võrgud: nende serverid, hüüdnimed, paroolid ja kanalid, millega nad liituvad |
| *Ülekanded* | DCC kaudu vastu võetud ja saadetud failid, kui kaugel igaüks on või kuidas see lõppes |

Juba avatud võrk tuuakse esile, mitte ei avata uuesti. Ilma pordita sisestatud serverini jõutakse TLS-iga pordil
6697; `+` pordi ees nõuab sellel TLS-i ning portidel 6697 ja 7000 on see alati.

## IRC aken

Kaardid on ülemisel real: esmalt võrgu olek, siis kanalid ja privaatvestlused avamise järjekorras. Kaart, milles on
midagi uut, on märgitud; kanal, milles klient enam pole, on näidatud sulgudes. Kaartide all olev rida on kanali
teema, olekus aga server ja selle viivitus.

| Klahv | Mida teeb |
|---|---|
| `Enter` | Ütleb kirjutatu või täidab `/command` |
| `Up`, `Down` | Mis sellel kaardil varem kirjutati |
| `Tab` | Lõpetab kursori ees oleva sõna: hüüdnime (viimati rääkinud esimesena; rea alguses järgneb `: `), `#channel` või `/command`. Uus `Tab` pakub järgmist |
| `PgUp`, `PgDn` | Kerib ridu; üles keritult loetakse saabuv paremas alanurgas kokku |
| `Ctrl+End` | Tagasi uusima rea juurde |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Järgmine kaart, eelmine |
| `Alt+1`...`Alt+9` | Selle numbriga kaart |
| `Ctrl+W` | Sulgeb kaardi: kanalist lahkutakse, privaatvestlus unustatakse; olekus suletakse aken |

Iga kaart jätab meelde, mis sinna pooleldi kirjutati. Akna menüüs *IRC* on *Liitu...*, *Ava privaatvestlus...*,
*Hüüdnimi...*, *Eemal*, *Kanalite loend*, kaardid, *Vestle hüüdnimega* ja *Whois hüüdnimele* loendi kursori all
oleva hüüdnime jaoks, *Ühenda uuesti*, *Katkesta ühendus* ja *Sulge*; `Enter` loendis oleval hüüdnimel avab temaga
privaatvestluse. Ühendatud akna sulgemine küsib enne ja lahkub siis võrgust lahkumissõnumiga.

Rida, mis ei alga `/`-ga, öeldakse kaardile. Need käsud on kliendi enda omad; iga muu saadetakse serverile nii,
nagu see on kirjutatud (`/knock #channel` on `KNOCK #channel`), ning `//text` ütleb teksti koos kaldkriipsuga.

| Käsk | Mida teeb |
|---|---|
| `/join #channel [key]` | Liitub kanaliga (`#` võib ära jätta); mitmega komadega |
| `/part [#channel] [reason]` | Lahkub kanalist |
| `/msg nick text`, `/query nick [text]` | Ütleb midagi privaatselt; `/query` avab selle kaardi |
| `/me text` | Tegevus: *\* me lehvitab* |
| `/notice target text`, `/ctcp nick command` | Teade, CTCP päring (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Muudab hüüdnime |
| `/topic [text]` | Näitab või seab kanali teema |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Viskab välja, keelab (hüüdnimest saab `nick!*@*`), mõlemad |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Annab või võtab `@` ja `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Režiimid; kutse |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kes keegi on; kes on kanalis; serveri kanalid |
| `/away [text]`, `/back` | Eemal sõnumiga, ja tagasi |
| `/dcc send nick [file]`, `/dcc chat nick` | Saadab faili, pakub vestlust (vt *DCC* allpool) |
| `/clear`, `/close` | Tühjendab kaardi (siin, mitte selle logi); sulgeb selle |
| `/quit [reason]` | Lahkub võrgust; aken jääb alles |
| `/raw line` | Saadab rea serverile nii, nagu see on |

Teiste saadetud paksu kirja ja värve näidatakse nagu mIRC-s (seade *Näita mIRC värve* lülitab need välja). Nende
saatmiseks kirjutage `%B` paksu kirja jaoks, `%C` ja värvi number värvi jaoks (`%C4red`), `%I` kaldkiri, `%U`
allajoonimine, `%R` pööratud värvid, `%O` nende kõigi lõpetamiseks ja `%%` protsendimärgi jaoks: `Ctrl+B` ja
`Ctrl+K` on Navigatori enda klahvid.

Rida, mis nimetab hüüdnime või mõnda sõna loendist *Esiletõstusõnad*, on esiletõst: see värvitakse vastavalt, selle
kaart märgitakse, terminali kõll heliseb ja kui terminal pole esiplaanil, annab sellest teada töölaua teavitus.
Privaatsõnum loetakse samuti esiletõstuks.

## Võrgud

*Võrgud...* loetleb salvestatud võrgud, mida hoitakse failis `networks.toml` plugina andmekataloogis
(`~/.local/share/navigator/plugin-data/irc/`). *Lisa...* ja *Muuda...* avavad ühe võrgu:

- *Serverid*: proovitakse järjest, komaga eraldatult, kirjutatud nii, nagu *Ühenda...* neid võtab.
- *Hüüdnimi* ja *Varuhüüdnimed*: kasutatav hüüdnimi ja need, mida proovitakse, kui see on võetud (seejärel hüüdnimi
  lisatud `_`-ga). Tühjaks jäetuna on hüüdnimi seadest *Hüüdnimi*.
- *Kasutajanimi*, *Tegelik nimi*: see, mida näitab `WHOIS`.
- *SASL*: võrgu teenustesse sisselogimine enne millegagi liitumist -- *PLAIN* kontoga *Konto* (muidu hüüdnimega) ja
  selle parooliga või *EXTERNAL* kliendi sertifikaadiga *Sertifikaat* (PEM-fail koos võtmega, mida esitab ka TLS).
- *Serveri parool*, *SASL parool* ja *NickServ parool*: hoitakse töölaua võtmerõngas, mitte kunagi failis. Ilma
  võtmerõngata ei hoita midagi ning SASL- ja NickServi paroole küsitakse võrguga ühendumisel.
- *Automaatliitumine*: kanalid, millega pärast ühendumist liitutakse, komaga eraldatult; `#channel key` võtmega
  kanali jaoks.
- *Käsud*: kirjutatakse pärast ühendumist, enne liitumist: `/mode me +x; /msg HostServ ON`, eraldajaks `;`.
- *Tuvasta end NickServis*: pärast ühendumist saadetakse NickServile `IDENTIFY` -- võrgule, millel pole SASL-i.
- *Ühenda käivitumisel*: võrguga ühendutakse Navigatori käivitumisel (kui seade *Ühenda käivitumisel* on sees).

Katkenud ühendus luuakse uuesti pärast ootamist, mis iga kord pikeneb, ja kanalitega, millega oldi liitunud,
liitutakse uuesti. Kaks minutit vaikinud serverilt küsitakse, kas ta on olemas; kui ta vaikib veel kaks minutit,
temast lahkutakse ja ühendutakse uuesti. Saadetav läheb välja serveri tempos, nii et pikka kleebet ei peeta
üleujutamiseks.

*Valikud > Salvesta töölaud* jätab meelde iga võrgu akna ja selle kaardid: töölaua laadimine ühendub uuesti ja
liitub kanalitega uuesti.

## Logid

Iga kaardi read kirjutatakse plugina andmekataloogis faili `logs/NETWORK/TAB/YYYY-MM-DD.log` lihttekstina, üks rida
korraga -- `12:00:05 <ada> morning all` --, mida `F3` näitab. Kui kaart uuesti avaneb, loetakse selle viimased read
logidest tagasi, rea *Read logist* kohale. *Logi iga kaart* lülitab logid välja.

## DCC

DCC saadab faile ja vestlusi otse kahe kliendi vahel, ilma serverita.

- Pakutud faili kohta küsitakse, näidates selle nime ja suurust. Vastu võetuna läheb see kataloogi *Allalaadimiste
  kataloog* -- muidu töölaua allalaadimiste kataloogi, muidu `downloads` plugina andmekataloogis --, teise nime all,
  kui sama nimega fail juba on; kui seal on sama nimega lühem fail, küsitakse selle ülejäänud osa.
- `/dcc send nick file` või *Saada IRC DCC-ga...* paneeli faili paremklõpsumenüüs pakub faili; ainult `/dcc send nick`
  küsib, millist, pakkudes esimesena paneeli kursori all olevat faili.
- `/dcc chat nick` või pakutud ja vastu võetud vestlus avab kaardi nimega `=nick`, kus kirjutatu läheb otse teisele
  poolele.
- *Ülekanded* loetleb iga ülekande: vastu võetud (`<-`) või saadetud (`->`), kui palju sellest, kui kiiresti või
  kuidas see lõppes. `Del` tühistab kursori all oleva.

Ruuteri taga peab teine klient sellesse jõudma: määrake *DCC pordid* (`5000-5010`) ja suunake need sellesse
arvutisse ning *DCC aadress* aadressiks, mida väljastpoolt nähakse.

## Seaded

*Valikud > Seaded > IRC klient* sisaldab vaikimisi *Hüüdnimi* ja *Tegelik nimi*, *Lahkumissõnum*, *Esiletõstusõnad*
(komaga eraldatult), kuidas iga rea aega näidatakse (*Aja vorming*, nagu `%H:%M`; tühi -- ei näidata), mitu rida iga
kaart hoiab, ning lülitid: *Näita mIRC värve*, *Kõll esiletõstul*, *Teavita esiletõstul*, *Logi iga kaart* ja
*Ühenda käivitumisel*; ning DCC *Allalaadimiste kataloog*, *DCC pordid* ja *DCC aadress*.
