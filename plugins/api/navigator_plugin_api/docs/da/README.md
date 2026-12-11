# API-klient

![En anmodning i API-klienten: metode og URL, miljøet, anmodningens sider og den JSON, der kom tilbage](shots/api-request.svg)

API-klienten sender HTTP-anmodninger og viser, hvad der kommer tilbage, sådan som Postman og Bruno gør. Den gemmer
anmodninger på samme måde som Bruno: en **samling** er en mappe med en fil `bruno.json`, og hver anmodning er en
`.bru`-tekstfil i den, så en samling kan gennemses i et panel, holdes i git og også åbnes i Bruno.

`Enter` på en `.bru`-fil åbner anmodningen i dens vindue. Resten findes under *Værktøjer > Plugins > API-klient*:

| Punkt | Hvad det gør |
|---|---|
| *Ny anmodning...* | En anmodning i panelets mappe, navngivet i en boks. En mappe, der ikke hører til nogen samling, gøres til en |
| *Importér cURL...* | En indsat `curl`-kommando, åbnet som en ny anmodning |
| *Importér Postman...* | En Postman-samling (v2.1) gjort til en samling i en ny mappe i panelets mappe |
| *Importér OpenAPI...* | Et OpenAPI 3-dokument (JSON eller YAML) gjort til en samling: en anmodning for hver operation, en mappe for hvert tag, et miljø for hver server |
| *Miljøer...* | Miljøerne i den samling, panelet står i |
| *Historik...* | Hvad der er sendt, nyeste først |

## Anmodningsvinduet

Den øverste linje har metoden, URL'en og *Send*; linjen under den **miljøet**, som anmodningens `{{variables}}`
udfyldes fra. Under dem er anmodningens sider:

- *Parametre*: forespørgselsstrengen. Den følger URL'en, og URL'en følger den.
- *Headere*: anmodningens egne headere. Dem fra dens mapper og fra samlingen (`folder.bru`, `collection.bru`)
  tilføjes, når den sendes, og anmodningens egne vinder.
- *Indhold*: dens art -- intet, JSON, tekst, XML, en URL-kodet formular eller en multipart-formular -- og dens tekst
  i editoren eller dens felter. Et multipart-felt, hvis værdi er `@file(path)`, sender den fil.
- *Godkendelse*: ingen, *inherit* (mappens eller samlingens), Basic, Bearer, en API-nøgle i en header eller i
  forespørgselsstrengen, eller OAuth2-klientoplysninger, hvis token hentes én gang og beholdes, til det udløber.
- *Variabler*: anmodningens egne variabler.

På en side med linjer tilføjer `Ins` en, `Enter` redigerer den, `Del` sletter den, og `Space` skifter den mellem
sendt og gemt, men ikke sendt, som knapperne ved siden af listen gør.

Under siderne er det, der kom tilbage: status, hvor lang tid det tog og størrelsen, derefter indholdet -- JSON
indrykket og farvet, Markdown og HTML vist sådan som `F3` viser dem -- og headerne. En variabel, som intet sætter,
nævnes ved siden af miljøet og sendes, som den er skrevet.

| Tast | Hvad den gør |
|---|---|
| `Ctrl+Enter` | Send anmodningen. *Anmodning > Stop* stopper den |
| `F2` | Gem anmodningen i dens `.bru`-fil. En anmodning, der aldrig er gemt, beder om et navn |
| `F3` | Svarets indhold i et fremviservindue |
| `Shift+F3` | Et JSON-indhold som `F3`'s datatræ |
| `Shift+F2` | Gem svarets indhold i en fil |

*Anmodning > Kopiér som cURL* lægger anmodningen i udklipsholderen som en `curl`-kommando, med variablerne udfyldt og
godkendelsen tilføjet. Når den gemmes, beholdes også det, vinduet ikke viser: en samling lavet i Bruno beholder sine
scripts og tests, som API-klienten ikke kører.

## Variabler og miljøer

`{{name}}` i URL'en, en header, et felt eller indholdet udfyldes, når anmodningen sendes, fra den første af disse,
der sætter den: anmodningens egne variabler, dens mappers (den nærmeste først), det valgte miljø og derefter
samlingens egne. `{{process.env.NAME}}` læser `.env`-filen ved siden af `bruno.json` og derefter Navigators eget
miljø.

*Miljøer...* viser samlingens miljøer (`environments/NAME.bru`) og variablerne i hvert af dem. En variabel markeret
*Hemmelig* gemmer sin værdi i skrivebordets nøglering, aldrig i filen: filen nævner den kun, så en samling kan deles
uden sine adgangskoder og tokens. Uden en nøglering skriver du en hemmeligheds værdi i `.env`-filen under samme
navn.

## Historik

Hver sendt anmodning gemmes sammen med det, den fik tilbage. *Historik...* viser dem; filteret beholder de linjer, der
indeholder det, som skrives i det. `Enter` åbner en anmodning, som den blev sendt, ugemt og med sit svar vist; `F3`
viser svaret; `Del` sletter posten. *Ryd historik*, på siden *Opstart* i *Valg > Indstillinger*, tømmer den ved hver
start, ligesom Navigators egne historikker.

## I panelerne

Kolonnen *Metode*, når den er markeret i *Kolonneopsætning*, viser hver anmodnings metode ved siden af dens navn. Et
højreklik på en `.bru`-fil tilbyder *Åbn i API-klienten* og *Kopiér som cURL*, anmodningen som den er skrevet.

## Indstillinger

*Valg > Indstillinger > API-klient* har timeouten, om omdirigeringer følges og certifikater kontrolleres, det
største svarindhold der læses, hvor mange anmodninger historikken beholder, og om `Enter` på en `.bru`-fil åbner den
her. Pluginnet kræver `httpx`; uden det sendes intet, og anmodningsvinduet fortæller, hvad der skal installeres.
