# Programtillegg

Et programtillegg er kode som noen andre enn Navigators forfattere har skrevet, og som Navigator laster inn når det
starter. Et programtillegg kan legge til kommandoer, menyoppføringer, vinduer, innstillinger, panelkolonner,
tilkoblinger og arkivformater, eller nekte en handling (et programtillegg kan for eksempel hindre at bestemte filer
slettes). Programtillegg er ikke en del av DOS Navigator, som ikke hadde noen.

**Et programtillegg kjører med dine rettigheter**: det kan lese og endre alt du kan. Installer programtillegg fra
katalogen, der noen har lest programtilleggene, eller fra folk du stoler på.

Hver endring av programtilleggene trer i kraft neste gang Navigator starter. Navigator laster aldri inn eller ut et
programtillegg mens det kjører.

## Hvor programtillegg legger til i menyene

Programtillegg gjør ikke Navigators menyer lengre. Et spill ligger i `≡ > Spill`, som tar plassen til *Spill* så snart
et spilltillegg er installert, med Navigators eget spill først. Det et programtillegg legger til i en annen meny,
ligger i den menyens undermeny *Utvidelser* (`Verktøy > Utvidelser`, `Disk > Utvidelser`), slik det det legger til i
en høyreklikkmeny, ligger i den menyens undermeny *Utvidelser*. Hver av dem vises bare når et programtillegg har lagt
noe i den.

En funksjon som var en del av Navigator før den ble et av [Navigators egne programtillegg](#navigators-egne-programtillegg), beholder sin gamle
plass: *Fil > Prosjekter*, *Fil > Koding > Kryptering*, *Editor > Innstillinger > Delt forhåndsvisning*, *Editor > Språkserver*, *Disk > Mappestørrelser*, og oppføringene i *Verktøy >
Kobling* og *Verktøy > Eksternt skall*.

## Navigators egne programtillegg

Navigators forfattere skriver også disse programtilleggene, men de er ikke en del av Navigators pakker: installer et
fra [katalogen](#katalogen) eller med `nav plugin install ID`. Når det er installert, står håndboken under
*Utvidelser* på slutten av hjelpens innholdsfortegnelse.

| Programtillegg | Hva det legger til |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP- og FTPS-servere, Windows- og Samba-delinger, Amazon S3 og kompatibel lagring, og hvert fjernlager rclone har |
| `containers`, `k8s` | Docker- og Podman-containere, Android-enheter over adb, Kubernetes-poder |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument og andre vist som en side av `F3` |
| `encryption` | *Fil > Koding > Kryptering*, med GnuPG eller age |
| `dirsizes` | *Disk > Mappestørrelser*: hva som tar plassen under en mappe |
| `preview` | *Editor > Innstillinger > Delt forhåndsvisning*: Vis en Markdown- eller HTML-tekst gjengitt ved siden av seg selv |
| `lsp` | *Editor > Språkserver*: Åpne teksten på språkserveren lsp.ini angir for den |
| `api` | *Verktøy > Utvidelser > API-klient*: HTTP-forespørsler sendt og lagret slik Bruno lagrer dem, med miljøer og historikk; import fra Postman, OpenAPI og cURL |
| `irc` | *Verktøy > Utvidelser > IRC-klient*: IRC slik mIRC snakker det, en fane for hver kanal og privat samtale, med logger og filoverføringer via DCC |
| `projects` | *Fil > Prosjekter*: treet til en mappe ved siden av redigereren, filene i faner |
| `processes`, `services` | Prosesslisten og systemovervåkeren; systemets tjenester |
| `git`, `vcs` | gits logg, innsjekkinger og grener; statusbokstaver for git, Mercurial, Subversion og Jujutsu |

Katalogen viser resten: sikkerhetskopier, øyeblikksbilder, hvelv, etiketter, bilder, musikk, PDF-verktøy, en
musikkspiller, cron-jobber, en nettdeling, en assistent og spill.

## Boksen Utvidelser

`Alternativer > Utvidelser` viser hvert programtillegg med versjon og tilstand:

| Tilstand | Hva den betyr |
|---|---|
| Kjører | Lastet inn og i drift |
| Av | Deaktivert; Navigator laster det ikke inn |
| Mislyktes | Det utløste en feil under innlasting eller oppstart og ble utelatt. Linjene under listen sier først hvorfor; [`Hvorfor`](#når-et-programtillegg-mislykkes) viser hele rapporten |
| For en annen Navigator | Det ble skrevet for en annen versjon av Navigator, eller av grensesnittet for programtillegg, og lastes ikke inn |
| På etter omstart, Av etter omstart, Fjernes etter omstart, *versjon* etter omstart | En endring som venter på at Navigator starter igjen |

Linjene under listen gjelder programtillegget under markøren: hvorfor det mislyktes eller er utelatt, hvis det er det,
så beskrivelsen, kategorien og etikettene, og så hvor det kommer fra: installert av Navigator, installert med pip,
eller en mappe i `plugins/` ved siden av `navigator.ini`.

| Knapp | Hva den gjør |
|---|---|
| Aktiver, Deaktiver | Slår programtillegget på eller av fra neste oppstart. Det skrives i `navigator.ini`, under `[plugins]` |
| Fjern | Fjerner et programtillegg Navigator har installert, og spør om innstillingene, tabellene i databasen og filene også skal fjernes. Et programtillegg installert med pip fjernes med pip; et i `plugins/` ved å slette mappen |
| Installer | Installerer et programtillegg fra en fil eller en adresse (se nedenfor) |
| Katalog | Åpner [katalogen](#katalogen) |
| Oppsett | Åpner programtilleggets side i `Alternativer > Innstillinger`, for et kjørende programtillegg som har en |
| Hvorfor | For et programtillegg som mislyktes eller er utelatt: [hvorfor](#når-et-programtillegg-mislykkes), i sin helhet |
| Start på nytt | Starter Navigator igjen og beholder vinduene på skrivebordet, slik at endringene trer i kraft. Det spør om ulagrede tekster og arbeid i bakgrunnen slik som ved avslutning |
| Lukk | Lukker boksen. Det knappene gjorde, beholdes |

## Når et programtillegg mislykkes

`Hvorfor` åpner en boks med grunnen til at programtillegget mislyktes og, under den, rapporten Navigator skrev i
`errors.log` (ved siden av databasen sin) da programtillegget utløste en feil mens det ble importert, registrert eller
startet: feilen og kodelinjene den kom fra, der den siste linjen er selve feilen. `Kopier` legger grunnen og rapporten
på utklippstavlen, så de kan sendes til den som vedlikeholder programtillegget. Et programtillegg som ble utelatt før
noe av koden kjørte (`plugin.toml` kunne ikke leses, eller det er for en annen Navigator), har ingen rapport: grunnen
er alt som finnes.

Vanlige grunner:

| Grunn | Hva du gjør |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Programtillegget trenger et bibliotek som ikke er installert. Installer det på nytt fra katalogen, som installerer det det trenger, eller installer biblioteket |
| `... is not an installed package` | Et inngangspunkt navngir en pakke Python ikke finner: et programtillegg fjernet med pip, men ikke helt. Installer det på nytt eller fjern det med pip |
| `... has the id` | To programtillegg har samme id; det som blir funnet først, lastes inn, og det andre utelates |

## Katalogen

`Katalog` leser programtilleggsindeksen, listen over programtillegg som Navigators vedlikeholdere har lest, og viser
dem i et rutenett så stort som skjermen tillater. Skriv i `Søk` (eller bare skriv i rutenettet) for å beholde de
programtilleggene som har hvert skrevne ord i navnet, beskrivelsen eller etikettene. `Kategori` beholder dem av ett
slag: filer og stasjoner, visere og dokumenter, utvikling, system, multimedia, produktivitet, KI, spill, eller alle.
Hver rad viser:

| Kolonne | Hva den viser |
|---|---|
| Status | *Installert*, *Oppdatering* (en nyere utgave enn din er ute), *Ikke tilgjengelig* (ingen utgave passer for denne Navigator, Python eller datamaskin), eller ingenting: ikke installert |
| Programtillegg, Navn | Programtilleggets id og navn |
| Kategori | Hva slags programtillegg det er (på en skjerm som er bred nok; ellers vises det under rutenettet) |
| Nyeste | Den nyeste utgaven som passer for denne Navigator, Python og datamaskin |
| Installert | Versjonen du har, om noen |
| Beskrivelse | Hva det gjør (på en skjerm som er bred nok; ellers vises det under rutenettet) |

Installerte programtillegg tegnes i listens uthevingsfarge, oppdateringer i fet skrift og utilgjengelige svakt. Klikk
på en kolonnes tittel for å sortere etter den, og igjen for å snu rekkefølgen. Linjen over rutenettet teller de viste
programtilleggene, hvor mange som er installert og hvor mange som har en oppdatering. Under rutenettet står
beskrivelsen av programtillegget ved markøren, kategorien og etikettene, og hva som er installert av det.

Knappen ved siden av sier hva den vil gjøre: `Installer` installerer den nyeste passende utgaven, `Oppdater` erstatter
versjonen din med den, og den viser `Installert` (og gjør ingenting) når du har den nyeste. Å dobbeltklikke på en rad,
eller Enter på den, gjør det samme. Katalogen forblir åpen, og raden blir *Installert*, slik at du kan gå videre til
neste programtillegg. `Oppdater alle`, øverst, oppdaterer hvert programtillegg som har en oppdatering, det ene etter
det andre under en fremdriftslinje; `Avbryt` stopper når programtillegget som installeres, er ferdig, og et
programtillegg som mislykkes, nevnes til slutt mens resten likevel oppdateres. Det som er installert, kjører fra
Navigators neste oppstart: når du lukker katalogen, kommer du tilbake til boksen Utvidelser, der `Start på nytt` gjør
det.

Hvert programtillegg og hvert bibliotek det trenger, lastes ned og kontrolleres mot kontrollsummen indeksen oppgir; en
fil som avviker, avvises. Indeksen er signert, og Navigator kontrollerer signaturen når `gpg` er installert. Når linjen
nederst i katalogen sier at indeksen ikke er verifisert, kunne ikke Navigator kontrollere den, og stoler på den sikre
tilkoblingen og kontrollsummene.

## Installere fra en fil

`Installer` ber om et programtilleggs wheel (en `.whl`-fil), en `.zip` av pakken eller en `https://`-adresse til en av
dem. Ingen har gjennomgått et programtillegg installert på denne måten, så Navigator spør før det installeres.

## Fra kommandolinjen

Kommandoen `nav plugin` gjør det samme uten å åpne Navigator:

```
nav plugin list                    hvert programtillegg og tilstanden
nav plugin search WORDS            katalogens programtillegg med de ordene (--category ID: av ett slag)
nav plugin install NAME            et programtillegg fra katalogen (NAME==VERSION for én bestemt utgave)
nav plugin install FILE.whl        et programtillegg fra en fil eller en https://-adresse, etter å ha spurt
nav plugin update                  nyere utgaver av det katalogen installerte
nav plugin disable NAME            og enable
nav plugin remove NAME             --purge fjerner også innstillingene, tabellene og filene
nav plugin info NAME               hva programtillegget sier om seg selv, og hvor det ligger
```

`nav --no-plugins` starter Navigator uten noe programtillegg, noe som hjelper når et programtillegg hindrer Navigator
i å virke.

## Hvor programtillegg oppbevares

Navigator oppbevarer programtilleggene det installerer, i `~/.local/share/navigator/plugins/` (under `$XDG_DATA_HOME`
når den er satt), og et programtilleggs egne filer i `~/.local/share/navigator/plugin-data/`. Navigator laster ikke
inn noe programtillegg fra en mappe som en annen bruker kan endre. Hjelpesidene til et programtillegg står på
innholdssiden i denne hjelpen, under *Utvidelser*.
