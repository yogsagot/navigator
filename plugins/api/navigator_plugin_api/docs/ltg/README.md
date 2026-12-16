# API klients

![Pīprasejums API klientā: metode i URL, vide, pīprasejuma lopys i sajemtais JSON](shots/api-request.svg)

API klients syuta HTTP pīprasejumus i ruoda, kas atnuok atpakaļ, taipat kai Postman i Bruno. Pīprasejumus jis globoj
taipat kai Bruno: **kolekceja** ir direktoreja ar failu `bruno.json`, i kotrs pīprasejums tymā ir `.bru` teksta fails, tai
ka kolekceju var puorlyukuot panelī, globuot git i attaiseit ari Bruno.

`Enter` iz `.bru` faila attaisa pīprasejumu juo lūgā. Vys cytys ir *Reiki > Spraudni > API klients*:

| Īroksts | Kū tys dora |
|---|---|
| *Jauns pīprasejums...* | Pīprasejums paneļa direktorejā, nūsaukums teik vaicuots lūgā. Direktoreja, kura nav nivīnā kolekcejā, tūp par kolekceju |
| *Importēt cURL...* | Īlimāta `curl` komanda, attaiseita kai jauns pīprasejums |
| *Importēt Postman...* | Postman kolekceja (v2.1), puorvārsta kolekcejā jaunā direktorejā paneļa direktorejā |
| *Importēt OpenAPI...* | OpenAPI 3 dokuments (JSON voi YAML), puorvārsts kolekcejā: pīprasejums kotrai operacejai, direktoreja kotrai birkai, vide kotram serverim |
| *Vidis...* | Tuos kolekcejis vidis, kurā ir paneļs |
| *Viesture...* | Kas nūsyuteits, jaunuokais pyrmais |

## Pīprasejuma lūgs

Augšejā rindā ir metode, URL i *Syuteit*; rindā zam tuos -- **vide**, nu kurys teik aizpiļdeiti pīprasejuma
`{{variables}}`. Zam tūs ir pīprasejuma lopys:

- *Parametri*: vaicuojums. Tys sekoj URL, i URL sekoj jam.
- *Viersroksti*: pīprasejuma pošys viersroksti. Juo direktoreju i kolekcejis viersroksti (`folder.bru`, `collection.bru`)
  teik pīlykti syutūt, i, ka jī sakreit, uzvar pīprasejuma pošys.
- *Saturs*: juo veids -- nikaids, JSON, teksts, XML, URL kodāta forma voi multipart forma -- i juo teksts redaktorā voi
  juo lauki. Multipart lauks, kura vierteiba ir `@file(path)`, nūsyuta itū failu.
- *Autentifikaceja*: nikaida, *inherit* (direktorejis voi kolekcejis), Basic, Bearer, API atslāga viersrokstā voi
  vaicuojumā, voi OAuth2 klienta akreditacejis dati, kurūs marķīrs teik dabuots vīnreiz i globuots, cikom jam nabeidzās
  termiņš.
- *Maineigī*: pīprasejuma pošys maineigī.

Lopā ar rindom `Ins` pīlīk rindu, `Enter` jū lobuoj, `Del` jū dzēš, a `Space` puorslādz jū storp nūsyutamu i
globuotu, bet nanūsyutamu, taipat kai pūgys blokus sarokstam.

Zam lopu ir tys, kas atnuoce atpakaļ: statuss, cik ilgi tys aizjēme i lelums, tod saturs -- JSON ar īvylkumim i
kruosuots, Markdown i HTML tai, kai jūs ruoda `F3`, -- i viersroksti. Maineigais, kuru nikas naīstota, teik nūsaukts
blokus videi i nūsyuteits taids, kai uzraksteits.

| Tausteņs | Kū tys dora |
|---|---|
| `Ctrl+Enter` | Nūsyuta pīprasejumu. *Pīprasejums > Aptureit* jū aptur |
| `F2` | Saglobuoj pīprasejumu juo `.bru` failā. Vēļ nivīnreiz nasaglobuots pīprasejums vaicoj nūsaukumu |
| `F3` | Atbiļdis saturs skotuoja lūgā |
| `Shift+F3` | JSON saturs kai `F3` datu kūks |
| `Shift+F2` | Saglobuoj atbiļdis saturu failā |

*Pīprasejums > Kopēt kai cURL* īlīk pīprasejumu storpliktuvē kai `curl` komandu, ar aizpiļdeitim maineigajim i
pīlyktu autentifikaceju. Saglobuojūt palīk ari tys, kū lūgs naruoda: Bruno taiseita kolekceja patur sovus skriptus i
testus, kurūs API klients napalaiž.

## Maineigī i vidis

`{{name}}` URL, viersrokstā, laukā voi saturā teik aizpiļdeits, kod pīprasejums teik nūsyuteits, nu pyrmuo nu itim,
kurs jū īstota: pīprasejuma pošys maineigī, juo direktoreju maineigī (tyvuokuo pyrmuo), izavielātuo vide, tod kolekcejis
pošys maineigī. `{{process.env.NAME}}` nūlosa `.env` failu blokus `bruno.json`, tod Navigator pošys vidi.

*Vidis...* ruoda kolekcejis vidis (`environments/NAME.bru`) i kotrys vidis maineigūs. Maineigais, kurs atzeimuots
kai *Nūslāpums*, globoj sovu vierteibu dorbavērsmys atslāgu saiškī, nikod failā: fails jū viņ nūsauc, tai ka
kolekceju var daleit bez juos parūlem i marķīrim. Ka atslāgu saiška nav, īrakstit nūslāpuma vierteibu `.env` failā
ar tū pošu nūsaukumu.

## Viesture

Kotrs nūsyuteits pīprasejums teik globuots kūpā ar tū, kū jis dabuoja atpakaļ. *Viesture...* jūs ruoda; filtrs atstuoj
rindys, kurās ir tymā īraksteitais. `Enter` attaisa pīprasejumu taidu, kaids jis beja nūsyuteits, nasaglobuotu, ar
paruodeitu atbiļdi; `F3` ruoda atbiļdi; `Del` dzēš īrokstu. *Nūteireit viesturi* lūga *Īstatejumi > Īstatejumi*
lopā *Suokšona* jū iztukšoj kotrā suokšonā, taipat kai Navigator pošys viesturis.

## Panelūs

Kolona *Metode*, ka jei atzeimuota lūgā *Kolonu īstateišona*, ruoda kotra pīprasejuma metodi blokus juo nūsaukumam.
Klikšķs ar lobū pūgu iz `.bru` faila pīduovoj *Attaiseit API klientā* i *Kopēt kai cURL* -- pīprasejumu taidu, kaids
jis uzraksteits.

## Īstatejumi

*Īstatejumi > Īstatejumi > API klients* satur nūildzi, voi sekuot puoradresacejom i puorbaudeit sertifikatus,
leluokū nūlasamū atbiļdis saturu, cik pīprasejumu globoj viesture i voi `Enter` iz `.bru` faila jū attaisa ite.
Spraudnim vajag `httpx`; bez juo nikas nateik nūsyuteits, i pīprasejuma lūgs pasoka, kas juoinstalej.
