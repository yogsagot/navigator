# API klijent

![Zahtjev u API klijentu: metoda i URL, okruženje, stranice zahtjeva i JSON koji je stigao natrag](shots/api-request.svg)

API klijent šalje HTTP zahtjeve i prikazuje što se vraća, kao što to rade Postman i Bruno. Zahtjeve čuva onako kako
ih čuva Bruno: **kolekcija** je mapa s datotekom `bruno.json`, a svaki je zahtjev u njoj `.bru` tekstna datoteka,
pa se kolekcija može pregledavati u ploči, držati u gitu i otvoriti i u Brunu.

`Enter` na `.bru` datoteci otvara zahtjev u njegovom prozoru. Ostalo je u *Alati > Dodaci > API klijent*:

| Stavka | Što radi |
|---|---|
| *Novi zahtjev...* | Zahtjev u mapi ploče, imenovan u okviru. Mapa koja nije ni u jednoj kolekciji postaje kolekcija |
| *Uvezi cURL...* | Zalijepljena naredba `curl`, otvorena kao novi zahtjev |
| *Uvezi Postman...* | Postman kolekcija (v2.1) pretvorena u kolekciju u novoj mapi unutar mape ploče |
| *Uvezi OpenAPI...* | OpenAPI 3 dokument (JSON ili YAML) pretvoren u kolekciju: zahtjev za svaku operaciju, mapa za svaku oznaku, okruženje za svaki poslužitelj |
| *Okruženja...* | Okruženja kolekcije u kojoj je ploča |
| *Povijest...* | Što je poslano, najnovije prvo |

## Prozor zahtjeva

Gornji redak sadrži metodu, URL i *Pošalji*; redak ispod njega **okruženje** iz kojeg se popunjavaju
`{{variables}}` zahtjeva. Ispod njih su stranice zahtjeva:

- *Parametri*: upit. Prati URL, a URL prati njega.
- *Zaglavlja*: vlastita zaglavlja zahtjeva. Zaglavlja njegovih mapa i kolekcije (`folder.bru`, `collection.bru`)
  dodaju se pri slanju, a vlastita zaglavlja zahtjeva imaju prednost.
- *Tijelo*: njegova vrsta -- ništa, JSON, tekst, XML, URL-kodirani obrazac ili multipart obrazac -- i njegov tekst u
  uređivaču, ili njegova polja. Multipart polje čija je vrijednost `@file(path)` šalje tu datoteku.
- *Autentikacija*: ništa, *inherit* (mape ili kolekcije), Basic, Bearer, API ključ u zaglavlju ili u upitu, ili
  OAuth2 klijentske vjerodajnice, čiji se token dohvaća jednom i čuva dok ne istekne.
- *Varijable*: vlastite varijable zahtjeva.

Na stranici s redcima `Ins` dodaje redak, `Enter` ga uređuje, `Del` ga briše, a `Space` ga prebacuje između
poslanog i čuvanog, ali neposlanog, kao i gumbi pokraj popisa.

Ispod stranica je ono što se vratilo: status, koliko je trajalo i veličina, zatim tijelo -- JSON uvučen i obojen,
Markdown i HTML prikazani kako ih prikazuje `F3` -- i zaglavlja. Varijabla koju ništa ne postavlja navodi se pokraj
okruženja i šalje se onako kako je napisana.

| Tipka | Što radi |
|---|---|
| `Ctrl+Enter` | Šalje zahtjev. *Zahtjev > Zaustavi* ga zaustavlja |
| `F2` | Sprema zahtjev u njegovu `.bru` datoteku. Zahtjev koji nikad nije spremljen pita za ime |
| `F3` | Tijelo odgovora u prozoru preglednika |
| `Shift+F3` | JSON tijelo kao stablo podataka u `F3` |
| `Shift+F2` | Sprema tijelo odgovora u datoteku |

*Zahtjev > Kopiraj kao cURL* stavlja zahtjev u međuspremnik kao naredbu `curl`, s popunjenim varijablama i dodanom
autentikacijom. Spremanje zadržava i ono što prozor ne prikazuje: kolekcija napravljena u Brunu zadržava svoje
skripte i testove, koje API klijent ne pokreće.

## Varijable i okruženja

`{{name}}` u URL-u, zaglavlju, polju ili tijelu popunjava se pri slanju zahtjeva, iz prvog od ovih izvora koji ga
postavlja: vlastite varijable zahtjeva, varijable njegovih mapa (najbliža prva), odabrano okruženje, zatim vlastite
varijable kolekcije. `{{process.env.NAME}}` čita datoteku `.env` pokraj `bruno.json`, zatim Navigatorovo vlastito
okruženje.

*Okruženja...* navodi okruženja kolekcije (`environments/NAME.bru`) i varijable svakog od njih. Varijabla označena
kao *Tajna* čuva svoju vrijednost u privjesku ključeva radne površine, nikad u datoteci: datoteka je samo imenuje,
pa se kolekcija može dijeliti bez svojih lozinki i tokena. Bez privjeska ključeva upišite vrijednost tajne u
datoteku `.env` pod istim imenom.

## Povijest

Svaki poslani zahtjev čuva se zajedno s onim što je dobio natrag. *Povijest...* ih navodi; filtar zadržava retke koji
sadrže ono što je u njega upisano. `Enter` otvara zahtjev onakav kakav je poslan, nespremljen, s prikazanim
odgovorom; `F3` prikazuje odgovor; `Del` briše stavku. *Očisti povijest*, na stranici *Pokretanje* u *Mogućnosti >
Postavke*, prazni je pri svakom pokretanju, kao i Navigatorove vlastite povijesti.

## U pločama

Stupac *Metoda*, kad je označen u *Postavljanje stupaca*, prikazuje metodu svakog zahtjeva pokraj njegovog imena.
Desni klik na `.bru` datoteku nudi *Otvori u API klijentu* i *Kopiraj kao cURL*, zahtjev onakav kakav je napisan.

## Postavke

*Mogućnosti > Postavke > API klijent* sadrži vrijeme čekanja, prate li se preusmjeravanja i provjeravaju li se
certifikati, najveće tijelo odgovora koje se čita, koliko zahtjeva povijest čuva i otvara li ga `Enter` na `.bru`
datoteci ovdje. Dodatak treba `httpx`; bez njega ništa se ne šalje, a prozor zahtjeva kaže što instalirati.
