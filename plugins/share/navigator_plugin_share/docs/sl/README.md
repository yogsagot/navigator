# Spletna souporaba

Vtičnik za spletno souporabo pošilja datoteke v telefon, tablico ali drug računalnik v istem omrežju, brez kablov,
oblaka ali aplikacij: Navigator ponudi datoteke na začasni spletni strani, druga naprava pa jo odpre tako, da
skenira kodo QR.

## Souporaba

Izberite datoteke (in mape) ter izberite `Orodja > Vtičniki > Souporaba v omrežju...` ali *Deli v omrežju...* v
kontekstnem meniju (pod *Vtičniki*). Odpre se okno, v katerem so:

- koda QR: skenirajte jo s kamero telefona, da se stran odpre;
- naslov, ki ga vtipkate v brskalnik drugega računalnika (*Kopiraj naslov* ga postavi v odložišče);
- kolikokrat je bilo kaj preneseno, v naslovni vrstici in poleg naslova.

Stran navaja, kaj je v souporabi: vsako datoteko za prenos, vsako mapo kot zip njene vsebine in, kadar je stvari več,
vse skupaj kot en zip. Souporabo končate tako, da zaprete okno ali pritisnete *Ustavi*; konča se tudi, ko se
Navigator zapre. Medtem ko souporaba teče, lahko v Navigatorju delate naprej.

## Kaj je dobro vedeti o varnosti

- Naslov vsebuje naključno kodo. Naprava brez nje – ali z napačno – dobi *not found* in nič drugega ni nikoli
  ponujeno: samo to, kar ste izbrali, nikoli druge datoteke računalnika. Povezava v mapi v souporabi, ki vodi iz nje,
  je iz njenega zipa izpuščena.
- Souporaba je samo v lokalnem omrežju in traja le, dokler je njeno okno odprto.
- Stran je navaden HTTP, ne HTTPS: kdorkoli v istem omrežju, ki vidi naslov, bi lahko prenesel datoteke. Uporabljajte
  jo v omrežju, ki mu zaupate (doma, ne na Wi-Fi v kavarni).
- Požarni zid na tem računalniku lahko druge naprave zadrži zunaj: dovolite vrata, prikazana v naslovu, ali nastavite
  stalna vrata (spodaj) in dovolite ta.

## Prejemanje datotek

Ko je `allow_upload` vklopljen, ima stran tudi *Send files here* (»Pošlji datoteke sem«): datoteke, poslane s
telefona, pristanejo v mapi plošče pod svojimi imeni (oštevilčene, če je ime zasedeno), vsaka največ tako velika, kot
dovoljuje omejitev. Na začetku izklopljeno.

## Nastavitve

V `navigator.ini`, pod `[plugin_share]`:

| Nastavitev | Kaj naredi |
|---|---|
| `allow_upload` | Stran sprejema datoteke, poslane nanjo (na začetku izklopljeno) |
| `max_upload_mib` | Največja datoteka, ki jo je mogoče poslati, v MiB (2048) |
| `address` | Naslov, na katerem poteka souporaba; prazno pomeni naslov tega računalnika v lokalnem omrežju |
| `port` | Vrata; 0 (na začetku) pomeni katera koli prosta |

Koda QR potrebuje paket Python `segno`; brez njega okno prikaže samo naslov.
