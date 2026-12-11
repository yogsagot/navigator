# Lisamoodulid

Lisamoodul on kood, mille on kirjutanud keegi teine kui Navigatori autorid ja mille Navigator käivitudes laadib.
Lisamoodul võib lisada käske, menüükirjeid, aknaid, seadeid, paneeli veerge, ühendusi ja arhiivivorminguid või mõne
toimingu tagasi lükata (lisamoodul võib näiteks takistada teatud failide kustutamist). Lisamoodulid ei ole DOS
Navigatori osa, sellel neid polnud.

**Lisamoodul töötab teie õigustega**: see saab lugeda ja muuta kõike, mida teie saate. Paigaldage lisamooduleid
kataloogist, mille lisamooduleid on keegi lugenud, või inimestelt, keda usaldate.

Iga lisamoodulite muudatus jõustub, kui Navigator järgmine kord käivitub. Navigator ei laadi ega eemalda töötamise ajal
kunagi ühtegi lisamoodulit.

## Kuhu lisamoodulid menüüdes lisavad

Lisamoodulid ei tee Navigatori menüüsid pikemaks. Mäng on kohas `≡ > Mängud`, mis võtab *Mängu* koha üle kohe, kui
mõni mängu lisamoodul on paigaldatud, ja Navigatori enda mäng on esimene. See, mida lisamoodul mõnda teise menüüsse
lisab, on selle menüü alammenüüs *Pluginad* (`Tööriistad > Pluginad`, `Ketas > Pluginad`), nagu ka see, mida ta
paremklõpsu menüüsse lisab, on selle menüü alammenüüs *Pluginad*. Kumbki ilmub ainult siis, kui mõni lisamoodul on
sinna midagi pannud.

Funktsioon, mis oli Navigatori osa enne, kui sellest sai üks [Navigatori enda lisamoodulitest](#navigatori-enda-lisamoodulid), säilitab oma
vana koha: *Fail > Projektid*, *Fail > Kodeering > Krüpteerimine*, *Redigeeri > Valikud > Jagatud eelvaade*, *Redigeeri > Keeleserver*, *Ketas > Kataloogide suurused* ning menüüde
*Tööriistad > Ühendus* ja *Tööriistad > Kaugkest* kirjed.

## Navigatori enda lisamoodulid

Ka neid lisamooduleid kirjutavad Navigatori autorid, kuid need ei kuulu Navigatori pakettidesse: paigaldage mõni
[kataloogist](#kataloog) või käsuga `nav plugin install ID`. Pärast paigaldamist on selle juhend kirjas jaotises
*Pluginad* abi sisukorra lõpus.

| Lisamoodul | Mida see lisab |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP- ja FTPS-serverid, Windowsi ja Samba ühiskaustad, Amazon S3 ja ühilduvad salvestid ning iga rclone'i kaugkoha |
| `containers`, `k8s` | Dockeri ja Podmani konteinerid, Android-seadmed adb kaudu, Kubernetese podid |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument ja teised, mida `F3` näitab lehena |
| `encryption` | *Fail > Kodeering > Krüpteerimine*, GnuPG või age abil |
| `dirsizes` | *Ketas > Kataloogide suurused*: mis kataloogi all ruumi võtab |
| `preview` | *Redigeeri > Valikud > Jagatud eelvaade*: Näita Markdown- või HTML-teksti renderdatuna enda kõrval |
| `lsp` | *Redigeeri > Keeleserver*: Ava tekst keeleserveris, mille lsp.ini sellele määrab |
| `api` | *Tööriistad > Pluginad > API klient*: HTTP-päringud, mida saadetakse ja hoitakse nagu Brunos, keskkondade ja ajalooga; Postmani, OpenAPI ja cURL-i import |
| `irc` | *Tööriistad > Pluginad > IRC klient*: IRC nii, nagu mIRC seda räägib, kaart igale kanalile ja privaatvestlusele, logide ja DCC-failiülekannetega |
| `projects` | *Fail > Projektid*: kausta puu redaktori kõrval, selle failid sakkidel |
| `processes`, `services` | Protsesside loend ja süsteemimonitor; süsteemi teenused |
| `git`, `vcs` | giti logi, kommitid ja harud; olekutähed giti, Mercuriali, Subversioni ja Jujutsu jaoks |

Ülejäänud loetleb kataloog: varukoopiad, hetktõmmised, seifid, sildid, fotod, muusika, PDF-tööriistad, muusikamängija,
cron-tööd, veebijagamine, assistent ja mängud.

## Pluginate aken

`Valikud > Pluginad` loetleb iga lisamooduli koos selle versiooni ja olekuga:

| Olek | Mida see tähendab |
|---|---|
| Töötavad | Laaditud ja töös |
| Väljas | Keelatud; Navigator ei laadi seda |
| Ebaõnnestus | See tekitas laadimisel või käivitamisel vea ja jäeti välja. Loendi all olevad read ütlevad esmalt, miks; [`Miks`](#kui-lisamoodul-ebaõnnestub) näitab kogu aruannet |
| Teise Navigatori jaoks | See on kirjutatud Navigatori või selle lisamooduliliidese teise versiooni jaoks ja seda ei laadita |
| Sees taaskäivitusel, Väljas taaskäivitusel, Eemaldub taaskäivitusel, *versioon* taaskäivitusel | Muudatus, mis ootab Navigatori uut käivitumist |

Loendi all olevad read käivad kursori all oleva lisamooduli kohta: miks see ebaõnnestus või välja jäeti, kui nii läks,
seejärel selle kirjeldus, kategooria ja sildid, seejärel selle päritolu: Navigatori paigaldatud, pipiga paigaldatud
või kataloog `plugins/` faili `navigator.ini` kõrval.

| Nupp | Mida see teeb |
|---|---|
| Luba, Keela | Lülitab lisamooduli järgmisest käivitusest sisse või välja. See kirjutatakse faili `navigator.ini` jaotisse `[plugins]` |
| Eemalda | Eemaldab Navigatori paigaldatud lisamooduli ja küsib, kas eemaldada ka selle seaded, selle tabelid andmebaasis ja selle failid. Pipiga paigaldatud lisamoodul eemaldatakse pipiga; kataloogis `plugins/` olev selle kataloogi kustutamisega |
| Paigalda | Paigaldab lisamooduli failist või aadressilt (vt allpool) |
| Kataloog | Avab [kataloogi](#kataloog) |
| Seaded | Avab lisamooduli lehe menüüs `Valikud > Seaded`, töötava lisamooduli puhul, millel see on |
| Miks | Ebaõnnestunud või välja jäetud lisamooduli puhul: [miks](#kui-lisamoodul-ebaõnnestub), täielikult |
| Taaskäivita | Käivitab Navigatori uuesti, hoides töölaual olevad aknad alles, et muudatused jõustuksid. Salvestamata tekstide ja taustatöö kohta küsib see samamoodi nagu väljumisel |
| Sulge | Sulgeb akna. Nuppude tehtu jääb kehtima |

## Kui lisamoodul ebaõnnestub

`Miks` avab akna, kus on põhjus, miks lisamoodul ebaõnnestus, ja selle all aruanne, mille Navigator kirjutas faili
`errors.log` (oma andmebaasi kõrvale), kui lisamoodul tekitas impordi, registreerimise või käivitamise ajal vea: viga
ja koodiread, kust see tuli, viimane rida on viga ise. `Kopeeri` paneb põhjuse ja aruande lõikelauale, et saata need
lisamooduli hooldajale. Lisamoodulil, mis jäeti välja enne, kui ükski selle kood käivitus (selle `plugin.toml` ei
olnud loetav või see on teise Navigatori jaoks), aruannet pole: põhjus on kõik, mis on.

Sagedased põhjused:

| Põhjus | Mida teha |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Lisamoodul vajab teeki, mis pole paigaldatud. Paigaldage see uuesti kataloogist, mis paigaldab vajaliku, või paigaldage teek |
| `... is not an installed package` | Sisenemispunkt nimetab paketti, mida Python ei leia: pipiga eemaldatud, kuid mitte täielikult eemaldatud lisamoodul. Paigaldage see uuesti või eemaldage pipiga |
| `... has the id` | Kahel lisamoodulil on sama ID; esimesena leitu laaditakse ja teine jäetakse välja |

## Kataloog

`Kataloog` loeb lisamoodulite indeksit, Navigatori hooldajate loetud lisamoodulite loendit, ja näitab neid nii suures
ruudustikus, kui ekraan lubab. Tippige väljale `Otsi` (või tippige lihtsalt ruudustikus), et alles jätta lisamoodulid,
mille nimes, kirjelduses või siltides on iga tipitud sõna. `Kategooria` jätab alles ühe liigi omad: failid ja kettad,
vaaturid ja dokumendid, arendus, süsteem, multimeedia, tootlikkus, TI, mängud või kõik. Iga rida näitab:

| Veerg | Mida see näitab |
|---|---|
| Olek | *Paigaldatud*, *Uuendus* (ilmunud on teie omast uuem väljalase), *Pole saadaval* (ükski väljalase ei sobi sellele Navigatorile, Pythonile või arvutile) või mitte midagi: pole paigaldatud |
| Lisamoodul, Nimi | Lisamooduli ID ja nimi |
| Kategooria | Mis liiki lisamoodul see on (piisavalt laial ekraanil; muidu näidatakse seda ruudustiku all) |
| Uusim | Selle uusim väljalase, mis sobib sellele Navigatorile, Pythonile ja arvutile |
| Paigaldatud | Teie versioon, kui see on olemas |
| Kirjeldus | Mida see teeb (piisavalt laial ekraanil; muidu näidatakse seda ruudustiku all) |

Paigaldatud lisamoodulid joonistatakse loendi esiletõstuvärviga, uuendused paksus kirjas ja saadamatud kahvatult.
Klõpsake veeru pealkirjal, et selle järgi sortida, ja uuesti, et järjekord ümber pöörata. Ruudustiku kohal olev rida
loendab loetletud lisamoodulid, mitu on paigaldatud ja mitmel on uuendus. Ruudustiku all on kursori all oleva
lisamooduli kirjeldus, kategooria ja sildid ning see, mis sellest on paigaldatud.

Kõrval olev nupp ütleb, mida see teeb: `Paigalda` paigaldab uusima sobiva väljalaske, `Uuenda` asendab sellega teie
versiooni ja sellel on kiri `Paigaldatud` (ning see ei tee midagi), kui teil on uusim. Topeltklõps real või Enter
sellel teeb sama. Kataloog jääb avatuks ja selle rida muutub olekusse *Paigaldatud*, nii et saate minna järgmise
lisamooduli juurde. Üleval olev `Uuenda kõik` uuendab iga lisamooduli, millel on uuendus, ükshaaval edenemisriba all;
`Loobu` peatub, kui parasjagu paigaldatav lisamoodul on valmis, ja ebaõnnestunud lisamoodul nimetatakse lõpus, samal
ajal kui ülejäänud ikkagi uuendatakse. Paigaldatu töötab alates Navigatori järgmisest käivitusest: kataloogi
sulgemine viib tagasi Pluginate aknasse, kus `Taaskäivita` selle ära teeb.

Iga lisamoodul ja iga teek, mida see vajab, laaditakse alla ja kontrollitakse indeksis antud kontrollsumma vastu;
erinev fail lükatakse tagasi. Indeks on allkirjastatud ja Navigator kontrollib allkirja, kui `gpg` on paigaldatud. Kui
kataloogi alumine rida ütleb, et indeks pole kinnitatud, ei saanud Navigator seda kontrollida ning tugineb turvalisele
ühendusele ja kontrollsummadele.

## Paigaldamine failist

`Paigalda` küsib lisamooduli wheeli (`.whl`-faili), selle paketi `.zip`-faili või kumbagi `https://`-aadressi. Nii
paigaldatud lisamoodulit pole keegi üle vaadanud, seega küsib Navigator enne paigaldamist.

## Käsurealt

Käsk `nav plugin` teeb sama ilma Navigatori avamata:

```
nav plugin list                    iga lisamoodul ja selle olek
nav plugin search WORDS            kataloogi lisamoodulid nende sõnadega (--category ID: ühte liiki)
nav plugin install NAME            lisamoodul kataloogist (NAME==VERSION ühe väljalaske jaoks)
nav plugin install FILE.whl        lisamoodul failist või https://-aadressilt, pärast küsimist
nav plugin update                  uuemad väljalasked sellest, mida kataloog paigaldas
nav plugin disable NAME            ja enable
nav plugin remove NAME             --purge eemaldab ka selle seaded, tabelid ja failid
nav plugin info NAME               mida lisamoodul enda kohta ütleb ja kus see asub
```

`nav --no-plugins` käivitab Navigatori ilma ühegi lisamoodulita, mis aitab, kui mõni lisamoodul takistab Navigatoril
töötamast.

## Kus lisamooduleid hoitakse

Navigator hoiab enda paigaldatud lisamooduleid kataloogis `~/.local/share/navigator/plugins/` (kataloogis
`$XDG_DATA_HOME`, kui see on määratud) ja lisamooduli enda faile kataloogis `~/.local/share/navigator/plugin-data/`.
Navigator ei laadi ühtegi lisamoodulit kataloogist, mida mõni teine kasutaja saab muuta. Lisamooduli abilehed on
loetletud selle abi sisukorralehel jaotises *Pluginad*.
