# Assistent

Assistent-pluginnet beder Claude, Anthropics AI-model, om at forklare filer, skrive en shell-kommando til det, du
beskriver, og skrive commit-beskeder. Det sender kun noget, når du vælger en af dets kommandoer, og før en sessions
første forespørgsel fortæller det, hvad det sender.

Du skal bruge en API-nøgle fra Anthropic, som du får i Claude Console (`console.anthropic.com`). Angiv den i
`Valg > Indstillinger > Assistent` med *API-nøgle...* eller i miljøvariablen `ANTHROPIC_API_KEY`. Er Anthropics
kommandolinjeværktøj logget ind (`ant auth login`), bruges det, når der ikke er angivet nogen nøgle. Forespørgsler
faktureres til nøglens konto.

## Kommandoer

| Kommando | Hvor | Hvad den gør |
|---|---|---|
| *Forklar denne fil* | `Værktøjer > Plugins > Assistent`, en fils højrekliksmenu (under *Plugins*) | Sender filen under markøren og åbner Claudes forklaring i fremviseren: hvad filen er, hvordan den er bygget op, hvad der skiller sig ud |
| *Opsummér denne fil* | Samme sted | Filens kerne i nogle få sætninger og dens hovedpunkter |
| *Kommando ud fra beskrivelse...* | `Værktøjer > Plugins > Assistent` | Spørger, hvad kommandoen skal gøre, og sætter den kommando, Claude skriver, på kommandolinjen med en note om, hvad den gør. **Den køres ikke**: læs den, ret den om nødvendigt, og tryk selv på `Enter` |
| *Foreslå besked (Assistent)...* | Git-pluginnets Commit-vindue, menuen `Git-værktøjer` | Sender det klargjorte (`git diff --cached`) og sætter den besked, Claude skriver, i beskedlinjen. Redigér den, før du committer |

Svarene fra *Forklar* og *Opsummér* er Markdown-sider, som gemmes i Navigators cache-mappe, så du kan åbne dem igen
fra `Visningshistorik`.

## Hvad der sendes

- *Forklar* og *Opsummér*: filens navn og dens tekst. Er en fil større end grænsen i indstillingerne (256 KiB fra
  start), bliver du spurgt: du kan sende dens første del eller intet. Binære filer sendes ikke.
- *Kommando ud fra beskrivelse*: det, du skrev, stien til det aktive panels mappe, navnet på din shell og på dit
  styresystem. Ingen filnavne og intet filindhold.
- *Foreslå besked*: de klargjorte ændringer, op til samme grænse.

Den første forespørgsel i hver Navigator-session spørger før afsendelse og nævner, hvad der sendes, og modellen. Intet
sendes, når Navigator starter, når en mappe vises, eller når du ser en fil.

Når modellen afviser at svare, får du det at vide. Med Opus og Sonnet bærer forespørgslen Anthropics fallback på
serversiden: afviser én model af sikkerhedsgrunde, svarer i stedet en anden, som Anthropic vælger, inden for samme
forespørgsel.

## Indstillinger

`Valg > Indstillinger > Assistent`:

| Indstilling | Hvad den gør |
|---|---|
| *Model* | Claude Opus 5.5 (den mest kapable, fra start), Sonnet 5.5 (hurtigere, til den halve pris) eller Haiku 5.5 (den hurtigste og billigste) |
| *Indsats* | Hvor meget modellen tænker, før den svarer. *Mellem* fra start; *Høj* er langsommere og koster mere, *Lav* er hurtigere |
| *Højst afsendt af en fil* | Grænsen i KiB, over hvilken du bliver spurgt om en fil |
| *Spørg før en sessions første forespørgsel* | Slået fra spørges der ikke om noget, medmindre en fil er for stor |
| *API-nøgle...* | Angiver nøglen, som gemmes i skrivebordets nøglering, når *Gem i nøglering* er afkrydset, ellers i `navigator.ini` som almindelig tekst. En tom nøgle fjerner den. Linjen ved siden af fortæller, hvor den nøgle, der bruges, kommer fra |
