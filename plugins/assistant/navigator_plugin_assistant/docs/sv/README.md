# Assistent

Insticksprogrammet assistant ber Claude, Anthropics AI-modell, att förklara filer, skriva ett skalkommando för det du
beskriver och skriva commit-meddelanden. Det skickar något bara när du väljer ett av dess kommandon, och det säger vad
det skickar före en sessions första begäran.

Du behöver en API-nyckel från Anthropic, från Claude Console (`console.anthropic.com`). Ange den i
`Alternativ > Inställningar > Assistent` med *API-nyckel...* eller i miljövariabeln `ANTHROPIC_API_KEY`. Om
Anthropics kommandoradsverktyg är inloggat (`ant auth login`) används det när ingen nyckel är angiven. Begäranden
debiteras det konto som nyckeln hör till.

## Kommandon

| Kommando | Var | Vad det gör |
|---|---|---|
| *Förklara den här filen* | `Verktyg > Insticksprogram > Assistent`, en fils högerklicksmeny (under *Insticksprogram*) | Skickar filen under markören och öppnar Claudes förklaring i visaren: vad filen är, hur den är uppbyggd, vad som sticker ut |
| *Sammanfatta den här filen* | Samma | Filens kärna i några meningar och dess huvudpunkter |
| *Kommando från beskrivning...* | `Verktyg > Insticksprogram > Assistent` | Frågar vad kommandot ska göra och lägger kommandot som Claude skriver på kommandoraden, med en anteckning om vad det gör. **Det körs inte**: läs det, ändra det om du behöver och tryck `Enter` själv |
| *Föreslå meddelande (Assistent)...* | Git-insticksprogrammets Commit-fönster, menyn `Git` | Skickar det som är köat (`git diff --cached`) och lägger meddelandet som Claude skriver på meddelanderaden. Redigera det innan du gör commit |

Svaren från *Förklara* och *Sammanfatta* är Markdown-sidor som sparas i Navigators cachekatalog, så du kan öppna dem
igen från `Visningshistorik`.

## Vad som skickas

- *Förklara* och *Sammanfatta*: filens namn och dess text. För en fil som är större än gränsen i inställningarna
  (256 KiB från början) får du en fråga: du kan skicka dess första del eller ingenting. Binära filer skickas inte.
- *Kommando från beskrivning*: det du skrev, sökvägen till den aktiva panelens katalog, namnet på ditt skal och på
  ditt operativsystem. Inga filnamn och inget filinnehåll.
- *Föreslå meddelande*: de köade ändringarna, upp till samma gräns.

Den första begäran i varje Navigator-session frågar innan något skickas och anger vad som skickas och vilken modell.
Ingenting skickas när Navigator startar, när en katalog listas eller när du visar en fil.

När modellen avböjer att svara får du veta det. Med Opus och Sonnet bär begäran Anthropics reservlösning på
serversidan: om en modell avböjer av säkerhetsskäl svarar i stället en annan som Anthropic väljer, inom samma begäran.

## Inställningar

`Alternativ > Inställningar > Assistent`:

| Inställning | Vad den gör |
|---|---|
| *Modell* | Claude Opus 5.5 (den mest kapabla, från början), Sonnet 5.5 (snabbare, halva priset) eller Haiku 5.5 (den snabbaste och billigaste) |
| *Insats* | Hur mycket modellen tänker innan den svarar. *Medel* från början; *Hög* är långsammare och kostar mer, *Låg* är snabbare |
| *Högst skickat av en fil* | Gränsen i KiB över vilken du får en fråga om en fil |
| *Fråga före sessionens första begäran* | Av: ingenting frågas om inte en fil är för stor |
| *API-nyckel...* | Anger nyckeln, som sparas i skrivbordets nyckelring när *Spara i nyckelring* är markerat, annars i `navigator.ini` som klartext. En tom nyckel tar bort den. Raden bredvid visar var nyckeln som används kommer ifrån |
