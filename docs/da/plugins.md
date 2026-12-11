# Udvidelser

En udvidelse er kode, som en anden end Navigators forfattere har skrevet, og som Navigator indlæser, når det starter.
En udvidelse kan tilføje kommandoer, menupunkter, vinduer, indstillinger, panelkolonner, forbindelser og arkivformater,
eller afvise en handling (en udvidelse kan for eksempel forhindre, at bestemte filer slettes). Udvidelser er ikke en
del af DOS Navigator, som ikke havde nogen.

**En udvidelse kører med dine rettigheder**: den kan læse og ændre alt, hvad du kan. Installér udvidelser fra
kataloget, hvis udvidelser nogen har læst, eller fra folk, du stoler på.

Enhver ændring af udvidelserne træder i kraft, næste gang Navigator starter. Navigator indlæser eller fjerner aldrig en
udvidelse, mens det kører.

## Hvor udvidelser tilføjer til menuerne

Udvidelser gør ikke Navigators menuer længere. Et spil ligger i `≡ > Spil`, som træder i stedet for *Spil*, så snart
en spiludvidelse er installeret, med Navigators eget spil først. Det, en udvidelse tilføjer til en anden menu, ligger i
den menus undermenu *Plugins* (`Værktøjer > Plugins`, `Disk > Plugins`), ligesom det, den tilføjer til en
højrekliksmenu, ligger i den menus undermenu *Plugins*. Hver af dem vises kun, når en udvidelse har lagt noget i den.

En funktion, der var en del af Navigator, før den blev en af [Navigators egne udvidelser](#navigators-egne-udvidelser), beholder sin gamle
plads: *Fil > Projekter*, *Fil > Kodning > Kryptering*, *Editor > Indstillinger > Delt forhåndsvisning*, *Editor > Sprogserver*, *Disk > Mappestørrelser* og punkterne i *Værktøjer > Link* og
*Værktøjer > Fjernskal*.

## Navigators egne udvidelser

Navigators forfattere skriver også disse udvidelser, men de er ikke en del af Navigators pakker: installér en fra
[kataloget](#kataloget) eller med `nav plugin install ID`. Når den er installeret, står dens vejledning under
*Plugins* sidst i hjælpens indholdsfortegnelse.

| Udvidelse | Hvad den tilføjer |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP- og FTPS-servere, Windows- og Samba-delinger, Amazon S3 og kompatibelt lager, og hvert fjernlager, rclone har |
| `containers`, `k8s` | Docker- og Podman-containere, Android-enheder over adb, Kubernetes-pods |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument og andre vist som en side af `F3` |
| `encryption` | *Fil > Kodning > Kryptering*, med GnuPG eller age |
| `dirsizes` | *Disk > Mappestørrelser*: hvad der fylder under en mappe |
| `preview` | *Editor > Indstillinger > Delt forhåndsvisning*: Vis en Markdown- eller HTML-tekst gengivet ved siden af sig selv |
| `lsp` | *Editor > Sprogserver*: Åbn teksten på den sprogserver, lsp.ini nævner for den |
| `api` | *Værktøjer > Plugins > API-klient*: HTTP-anmodninger sendt og gemt, sådan som Bruno gemmer dem, med miljøer og historik; import fra Postman, OpenAPI og cURL |
| `irc` | *Værktøjer > Plugins > IRC-klient*: IRC, som mIRC taler det, en fane til hver kanal og privat samtale, med logge og filoverførsler via DCC |
| `projects` | *Fil > Projekter*: en mappes træ ved siden af editoren, dens filer i faneblade |
| `processes`, `services` | Proceslisten og systemovervågningen; systemets tjenester |
| `git`, `vcs` | gits log, commits og grene; statusbogstaver for git, Mercurial, Subversion og Jujutsu |

Kataloget viser resten: sikkerhedskopier, øjebliksbilleder, bokse, mærker, fotos, musik, PDF-værktøjer, en
musikafspiller, cron-job, en webdeling, en assistent og spil.

## Boksen Plugins

`Valg > Plugins` viser hver udvidelse med dens version og dens tilstand:

| Tilstand | Hvad den betyder |
|---|---|
| Kører | Indlæst og i gang |
| Fra | Deaktiveret; Navigator indlæser den ikke |
| Mislykkedes | Den udløste en fejl under indlæsning eller start og blev udeladt. Linjerne under listen siger først hvorfor; [`Hvorfor`](#når-en-udvidelse-mislykkes) viser hele rapporten |
| Til en anden Navigator | Den blev skrevet til en anden version af Navigator eller af dens udvidelsesgrænseflade og indlæses ikke |
| Til efter genstart, Fra efter genstart, Fjernes efter genstart, *version* efter genstart | En ændring, der venter på, at Navigator starter igen |

Linjerne under listen handler om udvidelsen under markøren: hvorfor den mislykkedes eller er udeladt, hvis den er,
derefter dens beskrivelse, dens kategori og mærker, og så hvor den kommer fra: installeret af Navigator, installeret
med pip eller en mappe i `plugins/` ved siden af `navigator.ini`.

| Knap | Hvad den gør |
|---|---|
| Aktivér, Deaktivér | Slår udvidelsen til eller fra fra næste start. Det skrives i `navigator.ini` under `[plugins]` |
| Fjern | Fjerner en udvidelse, Navigator har installeret, og spørger, om dens indstillinger, dens tabeller i databasen og dens filer også skal fjernes. En udvidelse installeret med pip fjernes med pip; en i `plugins/` ved at slette dens mappe |
| Installér | Installerer en udvidelse fra en fil eller en adresse (se nedenfor) |
| Katalog | Åbner [kataloget](#kataloget) |
| Opsætning | Åbner udvidelsens side under `Valg > Indstillinger` for en kørende udvidelse, der har en |
| Hvorfor | For en udvidelse, der mislykkedes eller er udeladt: [hvorfor](#når-en-udvidelse-mislykkes), i sin helhed |
| Genstart | Starter Navigator igen og beholder vinduerne på skrivebordet, så ændringerne træder i kraft. Den spørger om ikke-gemte tekster og arbejde i baggrunden ligesom ved afslutning |
| Luk | Lukker boksen. Det, knapperne har gjort, bevares |

## Når en udvidelse mislykkes

`Hvorfor` åbner en boks med grunden til, at udvidelsen mislykkedes, og under den rapporten, som Navigator skrev i
`errors.log` (ved siden af sin database), da udvidelsen udløste en fejl under import, registrering eller start: fejlen
og de kodelinjer, den kom fra, hvor den sidste linje er selve fejlen. `Kopiér` lægger grunden og rapporten på
udklipsholderen, så de kan sendes til den, der vedligeholder udvidelsen. En udvidelse, der blev udeladt, før noget af
dens kode kørte (dens `plugin.toml` kunne ikke læses, eller den er til en anden Navigator), har ingen rapport: grunden
er alt, der er.

Almindelige grunde:

| Grund | Hvad du gør |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Udvidelsen kræver et bibliotek, der ikke er installeret. Geninstallér den fra kataloget, som installerer det, den kræver, eller installér biblioteket |
| `... is not an installed package` | Et indgangspunkt nævner en pakke, som Python ikke kan finde: en udvidelse fjernet med pip, men ikke helt. Geninstallér den eller fjern den med pip |
| `... has the id` | To udvidelser har samme id; den, der findes først, indlæses, og den anden udelades |

## Kataloget

`Katalog` læser udvidelsesindekset, listen over udvidelser, som Navigators vedligeholdere har læst, og viser dem i et
gitter så stort, som skærmen tillader. Skriv i `Søg` (eller skriv bare i gitteret) for at beholde de udvidelser, der
har hvert skrevet ord i deres navn, beskrivelse eller mærker. `Kategori` beholder dem af én slags: filer og drev,
fremvisere og dokumenter, udvikling, system, multimedier, produktivitet, AI, spil, eller dem alle. Hver række viser:

| Kolonne | Hvad den viser |
|---|---|
| Status | *Installeret*, *Opdatering* (en nyere udgave end din er udkommet), *Ikke tilgængelig* (ingen udgave passer til denne Navigator, Python eller computer), eller ingenting: ikke installeret |
| Udvidelse, Navn | Udvidelsens id og dens navn |
| Kategori | Hvilken slags udvidelse det er (på en skærm, der er bred nok; ellers vises det under gitteret) |
| Nyeste | Dens nyeste udgave, der passer til denne Navigator, Python og computer |
| Installeret | Den version, du har, hvis nogen |
| Beskrivelse | Hvad den gør (på en skærm, der er bred nok; ellers vises det under gitteret) |

Installerede udvidelser tegnes i listens fremhævningsfarve, opdateringer med fed og utilgængelige svagt. Klik på en
kolonnes titel for at sortere efter den, og igen for at vende rækkefølgen. Linjen over gitteret tæller de viste
udvidelser, hvor mange der er installeret, og hvor mange der har en opdatering. Under gitteret står beskrivelsen af
udvidelsen ved markøren, dens kategori og mærker, og hvad der er installeret af den.

Knappen ved siden af siger, hvad den vil gøre: `Installér` installerer den nyeste passende udgave, `Opdatér` erstatter
din version med den, og der står `Installeret` (og den gør ingenting), når du har den nyeste. Et dobbeltklik på en
række, eller Enter på den, gør det samme. Kataloget forbliver åbent, og dets række skifter til *Installeret*, så du
kan gå videre til den næste udvidelse. `Opdater alle`, øverst, opdaterer hver udvidelse, der har en opdatering, den
ene efter den anden under en statuslinje; `Annuller` stopper, når den udvidelse, der installeres, er færdig, og en
udvidelse, der mislykkes, nævnes til sidst, mens resten stadig opdateres. Det installerede kører fra Navigators næste
start: når kataloget lukkes, kommer du tilbage til boksen Plugins, hvor `Genstart` klarer det.

Hver udvidelse og hvert bibliotek, den kræver, hentes og kontrolleres mod den kontrolsum, indekset angiver; en fil, der
afviger, afvises. Indekset er signeret, og Navigator kontrollerer signaturen, når `gpg` er installeret. Når linjen
nederst i kataloget siger, at indekset ikke er verificeret, kunne Navigator ikke kontrollere det og stoler på den
sikre forbindelse og kontrolsummerne.

## Installation fra en fil

`Installér` beder om en udvidelses wheel (en `.whl`-fil), en `.zip` af dens pakke eller en `https://`-adresse til en
af dem. Ingen har gennemgået en udvidelse installeret på denne måde, så Navigator spørger, før den installeres.

## Fra kommandolinjen

Kommandoen `nav plugin` gør det samme uden at åbne Navigator:

```
nav plugin list                    hver udvidelse og dens tilstand
nav plugin search WORDS            katalogets udvidelser med de ord (--category ID: af én slags)
nav plugin install NAME            en udvidelse fra kataloget (NAME==VERSION for én bestemt udgave)
nav plugin install FILE.whl        en udvidelse fra en fil eller en https://-adresse, efter at have spurgt
nav plugin update                  nyere udgaver af det, kataloget installerede
nav plugin disable NAME            og enable
nav plugin remove NAME             --purge fjerner også dens indstillinger, tabeller og filer
nav plugin info NAME               hvad udvidelsen siger om sig selv, og hvor den ligger
```

`nav --no-plugins` starter Navigator uden nogen udvidelse, hvilket hjælper, når en udvidelse forhindrer Navigator i at
virke.

## Hvor udvidelser opbevares

Navigator opbevarer de udvidelser, det installerer, i `~/.local/share/navigator/plugins/` (under `$XDG_DATA_HOME`, når
den er sat), og en udvidelses egne filer i `~/.local/share/navigator/plugin-data/`. Navigator indlæser ingen udvidelse
fra en mappe, som en anden bruger kan ændre. En udvidelses hjælpesider står på indholdssiden i denne hjælp under
*Plugins*.
