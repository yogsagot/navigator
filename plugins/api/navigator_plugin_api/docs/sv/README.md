# API-klient

![En begäran i API-klienten: metod och URL, miljön, begärans sidor och den JSON som kom tillbaka](shots/api-request.svg)

API-klienten skickar HTTP-begäranden och visar vad som kommer tillbaka, så som Postman och Bruno gör. Den sparar
begäranden på samma sätt som Bruno: en **samling** är en mapp med en fil `bruno.json`, och varje begäran är en
`.bru`-textfil i den, så att en samling kan bläddras i en panel, hållas i git och öppnas i Bruno också.

`Enter` på en `.bru`-fil öppnar begäran i dess fönster. Resten finns under *Verktyg > Insticksprogram > API-klient*:

| Post | Vad den gör |
|---|---|
| *Ny begäran...* | En begäran i panelens katalog, namngiven i en ruta. En katalog som inte hör till någon samling görs till en |
| *Importera cURL...* | Ett inklistrat `curl`-kommando, öppnat som en ny begäran |
| *Importera Postman...* | En Postman-samling (v2.1) gjord till en samling i en ny mapp i panelens katalog |
| *Importera OpenAPI...* | Ett OpenAPI 3-dokument (JSON eller YAML) gjort till en samling: en begäran för varje operation, en mapp för varje tagg, en miljö för varje server |
| *Miljöer...* | Miljöerna i den samling panelen står i |
| *Historik...* | Vad som har skickats, nyaste först |

## Begäransfönstret

Översta raden har metoden, URL:en och *Skicka*; raden under den **miljön** som begärans `{{variables}}` fylls i
från. Under dem finns begärans sidor:

- *Parametrar*: frågesträngen. Den följer URL:en, och URL:en följer den.
- *Huvuden*: begärans egna huvuden. Huvudena från dess mappar och samlingen (`folder.bru`, `collection.bru`) läggs
  till när den skickas, och begärans egna vinner.
- *Innehåll*: dess sort -- inget, JSON, text, XML, ett URL-kodat formulär eller ett multipart-formulär -- och dess text
  i redigeraren, eller dess fält. Ett multipart-fält vars värde är `@file(path)` skickar den filen.
- *Autentisering*: ingen, *inherit* (mappens eller samlingens), Basic, Bearer, en API-nyckel i ett huvud eller i
  frågesträngen, eller OAuth2-klientuppgifter, vars token hämtas en gång och behålls tills den går ut.
- *Variabler*: begärans egna variabler.

På en sida med rader lägger `Ins` till en, `Enter` redigerar den, `Del` tar bort den och `Space` växlar den mellan
skickad och sparad men inte skickad, som knapparna bredvid listan gör.

Under sidorna finns det som kom tillbaka: statusen, hur lång tid det tog och storleken, sedan innehållet -- JSON
indenterad och färgad, Markdown och HTML visade som `F3` visar dem -- och huvudena. En variabel som ingenting sätter
nämns bredvid miljön och skickas som den är skriven.

| Tangent | Vad den gör |
|---|---|
| `Ctrl+Enter` | Skicka begäran. *Begäran > Stoppa* stoppar den |
| `F2` | Spara begäran i dess `.bru`-fil. En begäran som aldrig sparats frågar efter ett namn |
| `F3` | Svarets innehåll i ett visarfönster |
| `Shift+F3` | Ett JSON-innehåll som `F3`:s dataträd |
| `Shift+F2` | Spara svarets innehåll i en fil |

*Begäran > Kopiera som cURL* lägger begäran i urklipp som ett `curl`-kommando, med variablerna ifyllda och
autentiseringen tillagd. När den sparas behålls det som fönstret inte visar: en samling gjord i Bruno behåller sina
skript och tester, som API-klienten inte kör.

## Variabler och miljöer

`{{name}}` i URL:en, ett huvud, ett fält eller innehållet fylls i när begäran skickas, från den första av dessa som
sätter den: begärans egna variabler, dess mappars (den närmaste först), den valda miljön och sedan samlingens egna.
`{{process.env.NAME}}` läser `.env`-filen bredvid `bruno.json` och sedan Navigators egen miljö.

*Miljöer...* listar samlingens miljöer (`environments/NAME.bru`) och variablerna i var och en. En variabel markerad
*Hemlig* sparar sitt värde i skrivbordets nyckelring, aldrig i filen: filen bara namnger den, så att en samling kan
delas utan sina lösenord och token. Utan nyckelring lägger du en hemlighets värde i `.env`-filen under samma namn.

## Historik

Varje skickad begäran sparas tillsammans med det som kom tillbaka. *Historik...* listar dem; filtret behåller de rader
som innehåller det som skrivs i det. `Enter` öppnar en begäran som den skickades, osparad, med sitt svar visat; `F3`
visar svaret; `Del` tar bort posten. *Rensa historik*, på sidan *Start* i *Alternativ > Inställningar*, tömmer den vid
varje start, liksom Navigators egna historiklistor.

## I panelerna

Kolumnen *Metod*, när den är markerad i *Kolumninställningar*, visar varje begärans metod bredvid dess namn. Ett
högerklick på en `.bru`-fil erbjuder *Öppna i API-klienten* och *Kopiera som cURL*, begäran som den är skriven.

## Inställningar

*Alternativ > Inställningar > API-klient* har tidsgränsen, om omdirigeringar följs och certifikat kontrolleras, det
största svarsinnehåll som läses, hur många begäranden historiken behåller och om `Enter` på en `.bru`-fil öppnar den
här. Insticksprogrammet behöver `httpx`; utan det skickas ingenting, och begäransfönstret säger vad som ska
installeras.
