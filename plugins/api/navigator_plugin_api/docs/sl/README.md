# Odjemalec API

![Zahteva v odjemalcu API: metoda in URL, okolje, strani zahteve in JSON, ki je prišel nazaj](shots/api-request.svg)

Odjemalec API pošilja zahteve HTTP in prikaže, kaj pride nazaj, tako kot Postman in Bruno. Zahteve hrani tako kot
Bruno: **kolekcija** je mapa z datoteko `bruno.json`, vsaka zahteva v njej pa je besedilna datoteka `.bru`, zato
lahko kolekcijo brskate v plošči, jo hranite v gitu in jo odprete tudi v Brunu.

`Enter` na datoteki `.bru` odpre zahtevo v njenem oknu. Vse drugo je v *Orodja > Vtičniki > Odjemalec API*:

| Vnos | Kaj naredi |
|---|---|
| *Nova zahteva...* | Zahteva v mapi plošče, poimenovana v pogovornem oknu. Mapa, ki ni v nobeni kolekciji, postane kolekcija |
| *Uvozi cURL...* | Prilepljen ukaz `curl`, odprt kot nova zahteva |
| *Uvozi Postman...* | Kolekcija Postman (v2.1), spremenjena v kolekcijo v novi mapi v mapi plošče |
| *Uvozi OpenAPI...* | Dokument OpenAPI 3 (JSON ali YAML), spremenjen v kolekcijo: zahteva za vsako operacijo, mapa za vsako oznako, okolje za vsak strežnik |
| *Okolja...* | Okolja kolekcije, v kateri je plošča |
| *Zgodovina...* | Kar je bilo poslano, najnovejše najprej |

## Okno zahteve

Zgornja vrstica vsebuje metodo, URL in *Pošlji*; vrstica pod njo **okolje**, iz katerega se izpolnijo
`{{variables}}` zahteve. Pod njima so strani zahteve:

- *Parametri*: poizvedba. Sledi URL-ju, URL pa sledi njej.
- *Glave*: lastne glave zahteve. Glave njenih map in kolekcije (`folder.bru`, `collection.bru`) se dodajo ob
  pošiljanju, lastne glave zahteve pa imajo prednost.
- *Telo*: njegova vrsta -- nič, JSON, besedilo, XML, URL-kodiran obrazec ali obrazec multipart -- in njegovo besedilo
  v urejevalniku ali njegova polja. Polje multipart z vrednostjo `@file(path)` pošlje to datoteko.
- *Overjanje*: nič, *inherit* (od mape ali kolekcije), Basic, Bearer, ključ API v glavi ali v poizvedbi ali
  odjemalske poverilnice OAuth2, katerih žeton se pridobi enkrat in hrani, dokler ne poteče.
- *Spremenljivke*: lastne spremenljivke zahteve.

Na strani z vrsticami `Ins` doda vrstico, `Enter` jo uredi, `Del` jo izbriše, `Space` pa jo preklaplja med
poslano ter hranjeno, a ne poslano, tako kot gumbi ob seznamu.

Pod stranmi je tisto, kar je prišlo nazaj: stanje, koliko je trajalo, in velikost, nato telo -- JSON zamaknjen in
obarvan, Markdown in HTML prikazana tako, kot ju prikaže `F3` -- in glave. Spremenljivka, ki je nič ne nastavi, je
navedena ob okolju in poslana tako, kot je zapisana.

| Tipka | Kaj naredi |
|---|---|
| `Ctrl+Enter` | Pošlje zahtevo. *Zahteva > Ustavi* jo ustavi |
| `F2` | Shrani zahtevo v njeno datoteko `.bru`. Zahteva, ki še ni bila nikoli shranjena, vpraša za ime |
| `F3` | Telo odziva v oknu pregledovalnika |
| `Shift+F3` | Telo JSON kot drevo podatkov v `F3` |
| `Shift+F2` | Shrani telo odziva v datoteko |

*Zahteva > Kopiraj kot cURL* postavi zahtevo v odložišče kot ukaz `curl`, z izpolnjenimi spremenljivkami in dodanim
overjanjem. Shranjevanje ohrani tudi tisto, česar okno ne prikaže: kolekcija, narejena v Brunu, obdrži svoje skripte
in teste, ki jih odjemalec API ne izvaja.

## Spremenljivke in okolja

`{{name}}` v URL-ju, glavi, polju ali telesu se izpolni ob pošiljanju zahteve, iz prvega od teh virov, ki ga
nastavi: lastne spremenljivke zahteve, spremenljivke njenih map (najbližja najprej), izbrano okolje, nato lastne
spremenljivke kolekcije. `{{process.env.NAME}}` prebere datoteko `.env` ob `bruno.json`, nato Navigatorjevo lastno
okolje.

*Okolja...* navede okolja kolekcije (`environments/NAME.bru`) in spremenljivke vsakega od njih. Spremenljivka,
označena kot *Skrivnost*, hrani svojo vrednost v zbirki ključev namizja, nikoli v datoteki: datoteka jo le imenuje,
zato lahko kolekcijo delite brez njenih gesel in žetonov. Brez zbirke ključev vpišite vrednost skrivnosti v datoteko
`.env` pod istim imenom.

## Zgodovina

Vsaka poslana zahteva se hrani skupaj s tem, kar je dobila nazaj. *Zgodovina...* jih navede; filter obdrži
vrstice, ki vsebujejo tisto, kar je vanj vtipkano. `Enter` odpre zahtevo takšno, kot je bila poslana, neshranjeno,
s prikazanim odzivom; `F3` prikaže odziv; `Del` izbriše vnos. *Počisti zgodovino* na strani *Zagon* v *Možnosti >
Nastavitve* jo izprazni ob vsakem zagonu, tako kot Navigatorjeve lastne zgodovine.

## V ploščah

Stolpec *Metoda*, ko je označen v *Nastavitev stolpcev*, prikaže metodo vsake zahteve ob njenem imenu. Desni klik na
datoteko `.bru` ponudi *Odpri v odjemalcu API* in *Kopiraj kot cURL*, zahtevo takšno, kot je zapisana.

## Nastavitve

*Možnosti > Nastavitve > Odjemalec API* vsebuje časovno omejitev, ali se sledi preusmeritvam in preverjajo potrdila,
največje telo odziva, ki se prebere, koliko zahtev hrani zgodovina in ali `Enter` na datoteki `.bru` to odpre tukaj.
Vtičnik potrebuje `httpx`; brez njega se nič ne pošlje, okno zahteve pa pove, kaj namestiti.
