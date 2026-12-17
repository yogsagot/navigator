# Assistent

Assistent-utvidelsen ber Claude, Anthropics AI-modell, om å forklare filer, skrive en skallkommando for det du
beskriver, og skrive commit-meldinger. Den sender noe bare når du velger en av kommandoene dens, og den sier hva den
sender før øktens første forespørsel.

Du trenger en API-nøkkel fra Anthropic, fra Claude Console (`console.anthropic.com`). Angi den i
`Alternativer > Innstillinger > Assistent` med *API-nøkkel...*, eller i miljøvariabelen `ANTHROPIC_API_KEY`. Er
Anthropics kommandolinjeverktøy logget inn (`ant auth login`), brukes det når ingen nøkkel er angitt. Forespørslene
faktureres kontoen nøkkelen hører til.

## Kommandoer

| Kommando | Hvor | Hva den gjør |
|---|---|---|
| *Forklar denne filen* | `Verktøy > Utvidelser > Assistent`, høyreklikkmenyen til en fil (under *Utvidelser*) | Sender filen under markøren og åpner Claudes forklaring i visningen: hva filen er, hvordan den er bygd opp, hva som skiller seg ut |
| *Oppsummer denne filen* | Samme sted | Filens kjerne i noen få setninger og hovedpunktene dens |
| *Kommando fra beskrivelse...* | `Verktøy > Utvidelser > Assistent` | Spør hva kommandoen skal gjøre, og setter kommandoen Claude skriver på kommandolinjen, med en merknad som sier hva den gjør. **Den kjøres ikke**: les den, endre den om nødvendig, og trykk `Enter` selv |
| *Foreslå melding (Assistent)...* | Commit-vinduet til git-utvidelsen, menyen `Git` | Sender det som er klargjort (`git diff --cached`), og setter meldingen Claude skriver i meldingslinjen. Rediger den før du committer |

Svarene fra *Forklar* og *Oppsummer* er Markdown-sider som oppbevares i Navigators hurtigbufferkatalog, så du kan
åpne dem igjen fra `Visningshistorikk`.

## Hva som sendes

- *Forklar* og *Oppsummer*: filens navn og tekst. For en fil større enn grensen i innstillingene (256 KiB i
  utgangspunktet) blir du spurt: du kan sende den første delen av den eller ingenting. Binærfiler sendes ikke.
- *Kommando fra beskrivelse*: det du skrev, stien til katalogen i det aktive panelet, navnet på skallet ditt og på
  operativsystemet ditt. Ingen filnavn og ikke noe filinnhold.
- *Foreslå melding*: de klargjorte endringene, opp til den samme grensen.

Den første forespørselen i hver Navigator-økt spør før den sender, og sier hva som sendes og hvilken modell. Ingenting
sendes når Navigator starter, når en katalog listes, eller når du viser en fil.

Når modellen avslår å svare, får du beskjed om det. Med Opus og Sonnet har forespørselen med seg Anthropics
reserveløsning på serversiden: avslår én modell av sikkerhetshensyn, svarer en annen som Anthropic velger i stedet,
innenfor den samme forespørselen.

## Innstillinger

`Alternativer > Innstillinger > Assistent`:

| Innstilling | Hva den gjør |
|---|---|
| *Modell* | Claude Opus 5.5 (den mest kapable, i utgangspunktet), Sonnet 5.5 (raskere, til halv pris) eller Haiku 5.5 (den raskeste og billigste) |
| *Innsats* | Hvor mye modellen tenker før den svarer. *Middels* i utgangspunktet; *Høy* er tregere og koster mer, *Lav* er raskere |
| *Mest av en fil som sendes* | Grensen i KiB: for en fil over den blir du spurt |
| *Spør før øktens første forespørsel* | Av: ingenting spørres om, med mindre en fil er for stor |
| *API-nøkkel...* | Angir nøkkelen, oppbevart i skrivebordets nøkkelring når *Lagre i nøkkelring* er krysset av, ellers i `navigator.ini` som ren tekst. En tom nøkkel fjerner den. Linjen ved siden av sier hvor nøkkelen som brukes, kommer fra |
