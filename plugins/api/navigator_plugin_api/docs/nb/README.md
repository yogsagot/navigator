# API-klient

![En forespørsel i API-klienten: metode og URL, miljøet, forespørselens sider og JSON-en som kom tilbake](shots/api-request.svg)

API-klienten sender HTTP-forespørsler og viser hva som kommer tilbake, slik Postman og Bruno gjør. Den lagrer
forespørsler slik Bruno gjør: en **samling** er en mappe med en fil `bruno.json`, og hver forespørsel er en
`.bru`-tekstfil i den, så en samling kan blas i et panel, holdes i git og også åpnes i Bruno.

`Enter` på en `.bru`-fil åpner forespørselen i sitt vindu. Resten finnes under *Verktøy > Utvidelser > API-klient*:

| Oppføring | Hva den gjør |
|---|---|
| *Ny forespørsel...* | En forespørsel i panelets mappe, navngitt i en boks. En mappe som ikke hører til noen samling, gjøres til en |
| *Importer cURL...* | En innlimt `curl`-kommando, åpnet som en ny forespørsel |
| *Importer Postman...* | En Postman-samling (v2.1) gjort til en samling i en ny mappe i panelets mappe |
| *Importer OpenAPI...* | Et OpenAPI 3-dokument (JSON eller YAML) gjort til en samling: en forespørsel for hver operasjon, en mappe for hver tagg, et miljø for hver server |
| *Miljøer...* | Miljøene i samlingen panelet står i |
| *Historikk...* | Hva som er sendt, nyeste først |

## Forespørselsvinduet

Den øverste linjen har metoden, URL-en og *Send*; linjen under den **miljøet** som forespørselens `{{variables}}`
fylles inn fra. Under dem er forespørselens sider:

- *Parametere*: spørrestrengen. Den følger URL-en, og URL-en følger den.
- *Hoder*: forespørselens egne hoder. Hodene fra mappene dens og fra samlingen (`folder.bru`, `collection.bru`)
  legges til når den sendes, og forespørselens egne vinner.
- *Innhold*: typen -- ingen, JSON, tekst, XML, et URL-kodet skjema eller et multipart-skjema -- og teksten i
  redigereren, eller feltene. Et multipart-felt med verdien `@file(path)` sender den filen.
- *Autentisering*: ingen, *inherit* (mappens eller samlingens), Basic, Bearer, en API-nøkkel i et hode eller i
  spørrestrengen, eller OAuth2-klientlegitimasjon, der tokenet hentes én gang og beholdes til det utløper.
- *Variabler*: forespørselens egne variabler.

På en side med linjer legger `Ins` til en, `Enter` redigerer den, `Del` sletter den og `Space` veksler den mellom
sendt og beholdt, men ikke sendt, slik knappene ved siden av listen gjør.

Under sidene står det som kom tilbake: statusen, hvor lang tid det tok og størrelsen, deretter innholdet -- JSON
innrykket og farget, Markdown og HTML vist slik `F3` viser dem -- og hodene. En variabel som ingenting setter,
nevnes ved siden av miljøet og sendes slik den er skrevet.

| Tast | Hva den gjør |
|---|---|
| `Ctrl+Enter` | Send forespørselen. *Forespørsel > Stopp* stopper den |
| `F2` | Lagre forespørselen i `.bru`-filen dens. En forespørsel som aldri er lagret, ber om et navn |
| `F3` | Svarets innhold i et visningsvindu |
| `Shift+F3` | Et JSON-innhold som `F3`s datatre |
| `Shift+F2` | Lagre svarets innhold i en fil |

*Forespørsel > Kopier som cURL* legger forespørselen på utklippstavlen som en `curl`-kommando, med variablene fylt
inn og autentiseringen lagt til. Lagring beholder også det vinduet ikke viser: en samling laget i Bruno beholder
skriptene og testene sine, som API-klienten ikke kjører.

## Variabler og miljøer

`{{name}}` i URL-en, et hode, et felt eller innholdet fylles inn når forespørselen sendes, fra den første av disse
som setter den: forespørselens egne variabler, mappenes (den nærmeste først), det valgte miljøet og så samlingens
egne. `{{process.env.NAME}}` leser `.env`-filen ved siden av `bruno.json`, og så Navigators eget miljø.

*Miljøer...* viser samlingens miljøer (`environments/NAME.bru`) og variablene i hvert av dem. En variabel merket
*Hemmelig* lagrer verdien sin i skrivebordets nøkkelring, aldri i filen: filen nevner den bare, så en samling kan
deles uten passordene og tokenene sine. Uten nøkkelring legger du en hemmelighets verdi i `.env`-filen under samme
navn.

## Historikk

Hver sendte forespørsel lagres sammen med det den fikk tilbake. *Historikk...* viser dem; filteret beholder linjene
som inneholder det som skrives i det. `Enter` åpner en forespørsel slik den ble sendt, ulagret, med svaret vist; `F3`
viser svaret; `Del` sletter oppføringen. *Tøm historikk*, på siden *Oppstart* i *Alternativer > Innstillinger*, tømmer
den ved hver start, slik den gjør med Navigators egne historikklister.

## I panelene

Kolonnen *Metode*, når den er krysset av i *Kolonneoppsett*, viser hver forespørsels metode ved siden av navnet. Et
høyreklikk på en `.bru`-fil tilbyr *Åpne i API-klienten* og *Kopier som cURL*, forespørselen slik den er skrevet.

## Innstillinger

*Alternativer > Innstillinger > API-klient* har tidsavbruddet, om omdirigeringer følges og sertifikater
kontrolleres, det største svarinnholdet som leses, hvor mange forespørsler historikken beholder, og om `Enter` på en
`.bru`-fil åpner den her. Utvidelsen trenger `httpx`; uten den sendes ingenting, og forespørselsvinduet sier hva som
må installeres.
