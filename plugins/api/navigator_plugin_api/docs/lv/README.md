# API klients

![Pieprasījums API klientā: metode un URL, vide, pieprasījuma lapas un saņemtais JSON](shots/api-request.svg)

API klients sūta HTTP pieprasījumus un parāda, kas nāk atpakaļ, tāpat kā Postman un Bruno. Pieprasījumus tas glabā
tāpat kā Bruno: **kolekcija** ir mape ar failu `bruno.json`, un katrs pieprasījums tajā ir `.bru` teksta fails, tāpēc
kolekciju var pārlūkot panelī, glabāt git un atvērt arī Bruno.

`Enter` uz `.bru` faila atver pieprasījumu tā logā. Viss pārējais ir *Rīki > Spraudņi > API klients*:

| Vienums | Ko tas dara |
|---|---|
| *Jauns pieprasījums...* | Pieprasījums paneļa direktorijā, nosaukums tiek prasīts lodziņā. Direktorija, kas nav nevienā kolekcijā, kļūst par kolekciju |
| *Importēt cURL...* | Ielīmēta `curl` komanda, atvērta kā jauns pieprasījums |
| *Importēt Postman...* | Postman kolekcija (v2.1), pārvērsta kolekcijā jaunā mapē paneļa direktorijā |
| *Importēt OpenAPI...* | OpenAPI 3 dokuments (JSON vai YAML), pārvērsts kolekcijā: pieprasījums katrai operācijai, mape katrai birkai, vide katram serverim |
| *Vides...* | Tās kolekcijas vides, kurā atrodas panelis |
| *Vēsture...* | Kas nosūtīts, jaunākais vispirms |

## Pieprasījuma logs

Augšējā rindā ir metode, URL un *Sūtīt*; rindā zem tās -- **vide**, no kuras tiek aizpildīti pieprasījuma
`{{variables}}`. Zem tām ir pieprasījuma lapas:

- *Parametri*: vaicājums. Tas seko URL, un URL seko tam.
- *Galvenes*: pieprasījuma paša galvenes. Tā mapju un kolekcijas galvenes (`folder.bru`, `collection.bru`) tiek
  pievienotas sūtot, un, ja tās sakrīt, uzvar pieprasījuma paša galvenes.
- *Saturs*: tā veids -- nekāds, JSON, teksts, XML, URL kodēta forma vai multipart forma -- un tā teksts redaktorā
  vai tā lauki. Multipart lauks, kura vērtība ir `@file(path)`, nosūta šo failu.
- *Autentifikācija*: nekāda, *inherit* (mapes vai kolekcijas), Basic, Bearer, API atslēga galvenē vai vaicājumā,
  vai OAuth2 klienta akreditācijas dati, kuru marķieris tiek iegūts vienreiz un glabāts, līdz tas beidzas.
- *Mainīgie*: pieprasījuma paša mainīgie.

Lapā ar rindām `Ins` pievieno rindu, `Enter` to rediģē, `Del` to dzēš, bet `Space` pārslēdz to starp nosūtāmu un
glabātu, bet nenosūtāmu, tāpat kā pogas blakus sarakstam.

Zem lapām ir tas, kas nāca atpakaļ: statuss, cik ilgi tas aizņēma un izmērs, tad saturs -- JSON ar atkāpēm un
krāsās, Markdown un HTML tā, kā tos rāda `F3`, -- un galvenes. Mainīgais, kuru nekas neiestata, tiek nosaukts blakus
videi un nosūtīts tāds, kā uzrakstīts.

| Taustiņš | Ko tas dara |
|---|---|
| `Ctrl+Enter` | Nosūta pieprasījumu. *Pieprasījums > Apturēt* to aptur |
| `F2` | Saglabā pieprasījumu tā `.bru` failā. Vēl ne reizi nesaglabāts pieprasījums pajautā nosaukumu |
| `F3` | Atbildes saturs skatītāja logā |
| `Shift+F3` | JSON saturs kā `F3` datu koks |
| `Shift+F2` | Saglabā atbildes saturu failā |

*Pieprasījums > Kopēt kā cURL* ievieto pieprasījumu starpliktuvē kā `curl` komandu, ar aizpildītiem mainīgajiem un
pievienotu autentifikāciju. Saglabājot paliek arī tas, ko logs nerāda: Bruno veidota kolekcija patur savus skriptus
un testus, kurus API klients nepalaiž.

## Mainīgie un vides

`{{name}}` URL, galvenē, laukā vai saturā tiek aizpildīts, kad pieprasījums tiek nosūtīts, no pirmā no šiem, kas to
iestata: pieprasījuma paša mainīgie, tā mapju mainīgie (vistuvākā vispirms), izvēlētā vide, tad kolekcijas pašas
mainīgie. `{{process.env.NAME}}` nolasa `.env` failu blakus `bruno.json`, tad paša Navigator vidi.

*Vides...* uzskaita kolekcijas vides (`environments/NAME.bru`) un katras vides mainīgos. Mainīgais, kas atzīmēts kā
*Noslēpums*, glabā savu vērtību darbvirsmas atslēgu glabātuvē, nekad failā: fails to tikai nosauc, tāpēc kolekciju
var koplietot bez tās parolēm un marķieriem. Ja atslēgu glabātuves nav, ierakstiet noslēpuma vērtību `.env` failā
ar to pašu nosaukumu.

## Vēsture

Katrs nosūtītais pieprasījums tiek glabāts kopā ar to, ko tas saņēma atpakaļ. *Vēsture...* tos uzskaita; filtrs atstāj
rindas, kurās ir tajā ierakstītais. `Enter` atver pieprasījumu tādu, kāds tas tika nosūtīts, nesaglabātu, ar parādītu
atbildi; `F3` parāda atbildi; `Del` dzēš ierakstu. *Notīrīt vēsturi* loga *Iestatījumi > Uzstādījumi* lapā
*Startēšana* to iztukšo katrā startēšanas reizē, tāpat kā paša Navigator vēstures.

## Paneļos

Kolonna *Metode*, ja tā atzīmēta logā *Kolonnu iestatīšana*, rāda katra pieprasījuma metodi blakus tā nosaukumam. Klikšķis
ar labo pogu uz `.bru` faila piedāvā *Atvērt API klientā* un *Kopēt kā cURL* -- pieprasījumu tādu, kāds tas
uzrakstīts.

## Uzstādījumi

*Iestatījumi > Uzstādījumi > API klients* satur noildzi, vai sekot pāradresācijām un pārbaudīt sertifikātus,
lielāko nolasāmo atbildes saturu, cik pieprasījumu glabā vēsture un vai `Enter` uz `.bru` faila to atver šeit.
Spraudnim vajadzīgs `httpx`; bez tā nekas netiek nosūtīts, un pieprasījuma logs pasaka, kas jāinstalē.
