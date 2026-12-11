# Klient API

![Požiadavka v klientovi API: metóda a URL, prostredie, stránky požiadavky a JSON, ktorý prišiel späť](shots/api-request.svg)

Klient API odosiela požiadavky HTTP a ukazuje, čo sa vráti, rovnako ako Postman a Bruno. Požiadavky uchováva tak ako
Bruno: **kolekcia** je priečinok so súborom `bruno.json` a každá požiadavka je v ňom textový súbor `.bru`, takže
kolekciu možno prechádzať v paneli, držať v gite a otvoriť aj v Bruno.

`Enter` na súbore `.bru` otvorí požiadavku v jej okne. Zvyšok je v *Nástroje > Zásuvné moduly > Klient API*:

| Položka | Čo robí |
|---|---|
| *Nová požiadavka...* | Požiadavka v adresári panela, pomenovaná v okne. Adresár, ktorý nie je v žiadnej kolekcii, sa stane kolekciou |
| *Importovať cURL...* | Vložený príkaz `curl`, otvorený ako nová požiadavka |
| *Importovať Postman...* | Kolekcia Postmanu (v2.1) prevedená na kolekciu v novom priečinku adresára panela |
| *Importovať OpenAPI...* | Dokument OpenAPI 3 (JSON alebo YAML) prevedený na kolekciu: požiadavka pre každú operáciu, priečinok pre každý tag, prostredie pre každý server |
| *Prostredia...* | Prostredia kolekcie, v ktorej je panel |
| *História...* | Čo bolo odoslané, najnovšie prvé |

## Okno požiadavky

Horný riadok obsahuje metódu, URL a *Odoslať*; riadok pod ním **prostredie**, z ktorého sa dopĺňajú `{{variables}}`
požiadavky. Pod nimi sú stránky požiadavky:

- *Parametre*: dopyt. Riadi sa URL a URL sa riadi ním.
- *Hlavičky*: vlastné hlavičky požiadavky. Hlavičky jej priečinkov a kolekcie (`folder.bru`, `collection.bru`) sa
  pridajú pri odoslaní, pričom vlastné hlavičky požiadavky majú prednosť.
- *Telo*: jeho druh – žiadne, JSON, text, XML, formulár kódovaný v URL alebo formulár multipart – a jeho text v
  editore, alebo jeho polia. Pole formulára multipart s hodnotou `@file(path)` odošle ten súbor.
- *Overenie*: žiadne, *inherit* (to z priečinka alebo kolekcie), Basic, Bearer, kľúč API v hlavičke alebo v dopyte,
  alebo klientske prihlasovacie údaje OAuth2, ktorých token sa získa raz a uchová, kým nevyprší.
- *Premenné*: vlastné premenné požiadavky.

Na stránke s riadkami `Ins` jeden pridá, `Enter` ho upraví, `Del` ho zmaže a `Space` ho prepína medzi odosielaným a
uchovaným, ale neodosielaným, rovnako ako tlačidlá vedľa zoznamu.

Pod stránkami je to, čo sa vrátilo: stav, trvanie a veľkosť, potom telo – JSON odsadený a zafarbený, Markdown a HTML
zobrazené tak, ako ich zobrazuje `F3` – a hlavičky. Premenná, ktorú nič nenastavuje, je uvedená vedľa prostredia a
odošle sa tak, ako je napísaná.

| Kláves | Čo robí |
|---|---|
| `Ctrl+Enter` | Odošle požiadavku. *Požiadavka > Zastaviť* ju zastaví |
| `F2` | Uloží požiadavku do jej súboru `.bru`. Nikdy neuložená požiadavka sa opýta na názov |
| `F3` | Telo odpovede v okne prehliadača |
| `Shift+F3` | Telo JSON ako dátový strom `F3` |
| `Shift+F2` | Uloží telo odpovede do súboru |

*Požiadavka > Kopírovať ako cURL* vloží požiadavku do schránky ako príkaz `curl`, s doplnenými premennými a pridaným
overením. Uloženie zachová aj to, čo okno neukazuje: kolekcia vytvorená v Bruno si ponechá svoje skripty a testy,
ktoré klient API nespúšťa.

## Premenné a prostredia

`{{name}}` v URL, hlavičke, poli alebo tele sa pri odoslaní požiadavky doplní z prvého z týchto miest, ktoré ju
nastavuje: vlastné premenné požiadavky, premenné jej priečinkov (najbližší prvý), zvolené prostredie a nakoniec
vlastné premenné kolekcie. `{{process.env.NAME}}` číta súbor `.env` vedľa `bruno.json`, potom vlastné prostredie
Navigatora.

*Prostredia...* vypíše prostredia kolekcie (`environments/NAME.bru`) a premenné každého z nich. Premenná označená ako
*Tajné* uchováva svoju hodnotu v kľúčenke pracovného prostredia, nikdy v súbore: súbor ju len pomenuje, takže
kolekciu možno zdieľať bez jej hesiel a tokenov. Bez kľúčenky zapíšte hodnotu tajnej premennej do súboru `.env` pod
rovnakým názvom.

## História

Každá odoslaná požiadavka sa uchová spolu s tým, čo sa vrátilo. *História...* ich vypíše; filter ponechá riadky,
ktoré obsahujú to, čo je doň napísané. `Enter` otvorí požiadavku tak, ako bola odoslaná, neuloženú a so zobrazenou
odpoveďou; `F3` zobrazí odpoveď; `Del` záznam zmaže. *Vymazať históriu* na stránke *Spustenie* v *Možnosti >
Nastavenia* ju vyprázdni pri každom spustení, rovnako ako vlastné histórie Navigatora.

## V paneloch

Stĺpec *Metóda*, zaškrtnutý v *Nastavenie stĺpcov*, ukazuje metódu každej požiadavky vedľa jej názvu. Kliknutie
pravým tlačidlom na súbor `.bru` ponúkne *Otvoriť v klientovi API* a *Kopírovať ako cURL*, požiadavku tak, ako je
napísaná.

## Nastavenia

*Možnosti > Nastavenia > Klient API* obsahuje časový limit, či sledovať presmerovania a overovať certifikáty,
najväčšie čítané telo odpovede, koľko požiadaviek história uchováva a či `Enter` na súbore `.bru` otvorí súbor tu.
Zásuvný modul potrebuje `httpx`; bez neho sa nič neodošle a okno požiadavky povie, čo nainštalovať.
