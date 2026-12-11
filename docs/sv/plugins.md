# Tillägg

Ett tillägg är kod som någon annan än Navigators upphovspersoner har skrivit och som Navigator läser in när det
startar. Ett tillägg kan lägga till kommandon, menyposter, fönster, inställningar, panelkolumner, anslutningar och
arkivformat, eller vägra en åtgärd (ett tillägg kan till exempel hindra att vissa filer raderas). Tillägg är inte en
del av DOS Navigator, som inte hade några.

**Ett tillägg körs med dina rättigheter**: det kan läsa och ändra allt som du kan. Installera tillägg från katalogen,
vars tillägg någon har läst, eller från personer du litar på.

Varje ändring av tilläggen gäller från nästa gång Navigator startar. Navigator läser aldrig in eller tar bort ett
tillägg medan det körs.

## Var tillägg lägger till i menyerna

Tillägg gör inte Navigators menyer längre. Ett spel finns i `≡ > Spel`, som tar platsen för *Spel* så snart ett
speltillägg är installerat, med Navigators eget spel först. Det som ett tillägg lägger till i en annan meny finns i
den menyns undermeny *Insticksprogram* (`Verktyg > Insticksprogram`, `Disk > Insticksprogram`), liksom det som det
lägger till i en högerklicksmeny finns i den menyns undermeny *Insticksprogram*. Var och en visas bara när något
tillägg har lagt något i den.

En funktion som var en del av Navigator innan den blev ett av [Navigators egna tillägg](#navigators-egna-tillägg) behåller sin gamla
plats: *Fil > Projekt*, *Fil > Kodning > Kryptering*, *Editor > Alternativ > Förhandsvisning bredvid*, *Editor > Språkserver*, *Disk > Katalogstorlekar*, och posterna i *Verktyg > Länk* och
*Verktyg > Fjärrskal*.

## Navigators egna tillägg

Navigators upphovspersoner skriver också dessa tillägg, men de ingår inte i Navigators paket: installera ett från
[katalogen](#katalogen) eller med `nav plugin install ID`. När det är installerat listas dess handbok under
*Insticksprogram* i slutet av hjälpens innehållsförteckning.

| Tillägg | Vad det lägger till |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | FTP- och FTPS-servrar, Windows- och Samba-resurser, Amazon S3 och kompatibel lagring, och varje fjärrlagring som rclone har |
| `containers`, `k8s` | Docker- och Podman-containrar, Android-enheter över adb, Kubernetes-poddar |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument och andra visade som en sida av `F3` |
| `encryption` | *Fil > Kodning > Kryptering*, med GnuPG eller age |
| `dirsizes` | *Disk > Katalogstorlekar*: vad som tar plats under en katalog |
| `preview` | *Editor > Alternativ > Förhandsvisning bredvid*: Visa en Markdown- eller HTML-text renderad bredvid sig själv |
| `lsp` | *Editor > Språkserver*: Öppna texten i den språkserver som lsp.ini anger för den |
| `api` | *Verktyg > Insticksprogram > API-klient*: HTTP-begäranden som skickas och sparas så som Bruno sparar dem, med miljöer och historik; import från Postman, OpenAPI och cURL |
| `irc` | *Verktyg > Insticksprogram > IRC-klient*: IRC som mIRC talar det, en flik för varje kanal och privat samtal, med loggar och filöverföringar via DCC |
| `projects` | *Fil > Projekt*: en mapps träd bredvid redigeraren, dess filer i flikar |
| `processes`, `services` | Processlistan och systemövervakaren; systemets tjänster |
| `git`, `vcs` | gits logg, incheckningar och grenar; statusbokstäver för git, Mercurial, Subversion och Jujutsu |

Katalogen listar resten: säkerhetskopior, ögonblicksbilder, valv, taggar, foton, musik, PDF-verktyg, en musikspelare,
cron-jobb, en webbdelning, en assistent och spel.

## Rutan Insticksprogram

`Alternativ > Insticksprogram` listar varje tillägg, med dess version och dess tillstånd:

| Tillstånd | Vad det betyder |
|---|---|
| Körs | Inläst och i gång |
| Av | Inaktiverat; Navigator läser inte in det |
| Misslyckades | Det gav ett fel när det lästes in eller startades, och utelämnades. Raderna under listan säger först varför; [`Varför`](#när-ett-tillägg-misslyckas) visar hela rapporten |
| För annan Navigator | Det skrevs för en annan version av Navigator, eller av dess tilläggsgränssnitt, och läses inte in |
| På efter omstart, Av efter omstart, Tas bort efter omstart, *version* efter omstart | En ändring som väntar på att Navigator startar igen |

Raderna under listan gäller tillägget under markören: varför det misslyckades eller utelämnas, om så är fallet, sedan
dess beskrivning, dess kategori och taggar, och sedan var det kommer ifrån: installerat av Navigator, installerat med
pip, eller en katalog i `plugins/` bredvid `navigator.ini`.

| Knapp | Vad den gör |
|---|---|
| Aktivera, Inaktivera | Slår på eller av tillägget från nästa start. Det skrivs i `navigator.ini`, under `[plugins]` |
| Ta bort | Tar bort ett tillägg som Navigator installerat, och frågar om även dess inställningar, dess tabeller i databasen och dess filer ska tas bort. Ett tillägg installerat med pip tas bort med pip; ett i `plugins/` genom att radera dess katalog |
| Installera | Installerar ett tillägg från en fil eller en adress (se nedan) |
| Katalog | Öppnar [katalogen](#katalogen) |
| Optioner | Öppnar tilläggets sida i `Alternativ > Inställningar`, för ett tillägg som körs och har en sådan |
| Varför | För ett tillägg som misslyckades eller utelämnas: [varför](#när-ett-tillägg-misslyckas), i sin helhet |
| Starta om | Startar Navigator igen och behåller fönstren på skrivbordet, så att ändringarna börjar gälla. Det frågar om osparade texter och arbete i bakgrunden som när man avslutar |
| Stäng | Stänger rutan. Det som knapparna gjort behålls |

## När ett tillägg misslyckas

`Varför` öppnar en ruta med orsaken till att tillägget misslyckades och, under den, rapporten som Navigator skrev i
`errors.log` (bredvid sin databas) när tillägget gav ett fel medan det importerades, registrerades eller startades:
felet och de kodrader det kom från, den sista raden själva felet. `Kopiera` lägger orsaken och rapporten på
urklipp, för att skicka till den som underhåller tillägget. Ett tillägg som utelämnades innan någon av dess kod
kördes (dess `plugin.toml` kunde inte läsas, eller det är för en annan Navigator) har ingen rapport: orsaken är allt
som finns.

Vanliga orsaker:

| Orsak | Vad du gör |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Tillägget behöver ett bibliotek som inte är installerat. Installera om det från katalogen, som installerar det som behövs, eller installera biblioteket |
| `... is not an installed package` | En ingångspunkt anger ett paket som Python inte hittar: ett tillägg som tagits bort med pip, men inte helt. Installera om eller ta bort det med pip |
| `... has the id` | Två tillägg har samma id; det som hittas först läses in och det andra utelämnas |

## Katalogen

`Katalog` läser tilläggsindexet, listan över tillägg som Navigators underhållare har läst, och visar dem i ett rutnät
så stort som skärmen tillåter. Skriv i `Sök` (eller skriv bara i rutnätet) för att behålla de tillägg som har varje
skrivet ord i sitt namn, sin beskrivning eller sina taggar. `Kategori` behåller dem av ett slag: filer och enheter,
visare och dokument, utveckling, system, multimedia, produktivitet, AI, spel, eller alla. Varje rad visar:

| Kolumn | Vad den visar |
|---|---|
| Status | *Installerad*, *Uppdatering* (en nyare utgåva än din har kommit), *Inte tillgänglig* (ingen utgåva passar denna Navigator, Python eller dator), eller ingenting: inte installerad |
| Tillägg, Namn | Tilläggets id och dess namn |
| Kategori | Vilket slags tillägg det är (på en tillräckligt bred skärm; annars visas det under rutnätet) |
| Senaste | Dess nyaste utgåva som passar denna Navigator, Python och dator |
| Installerad | Den version du har, om någon |
| Beskrivning | Vad det gör (på en tillräckligt bred skärm; annars visas det under rutnätet) |

Installerade tillägg ritas i listans markeringsfärg, uppdateringar i fetstil och otillgängliga svagt. Klicka på en
kolumns rubrik för att sortera efter den, och igen för att vända ordningen. Raden ovanför rutnätet räknar de listade
tilläggen, hur många som är installerade och hur många som har en uppdatering. Under rutnätet står beskrivningen av
tillägget vid markören, dess kategori och taggar, och vad som är installerat av det.

Knappen bredvid säger vad den kommer att göra: `Installera` installerar den nyaste passande utgåvan, `Uppdatera`
ersätter din version med den, och den lyder `Installerad` (och gör ingenting) när du har den senaste. Att dubbelklicka
på en rad, eller trycka Enter på den, gör samma sak. Katalogen förblir öppen, och dess rad blir *Installerad*, så att
du kan gå vidare till nästa tillägg. `Uppdatera alla`, högst upp, uppdaterar varje tillägg som har en uppdatering, det
ena efter det andra under en förloppsindikator; `Avbryt` stannar när tillägget som installeras är klart, och ett
tillägg som misslyckas nämns i slutet medan resten ändå uppdateras. Det som installeras körs från Navigators nästa
start: att stänga katalogen leder tillbaka till rutan Insticksprogram, där `Starta om` gör det.

Varje tillägg och varje bibliotek det behöver hämtas och kontrolleras mot den kontrollsumma som indexet anger; en fil
som skiljer sig vägras. Indexet är signerat, och Navigator kontrollerar signaturen när `gpg` är installerat. När raden
längst ned i katalogen säger att indexet inte är verifierat kunde Navigator inte kontrollera det, och förlitar sig på
den säkra anslutningen och kontrollsummorna.

## Installera från en fil

`Installera` frågar efter ett tilläggs wheel (en `.whl`-fil), en `.zip` av dess paket, eller en `https://`-adress till
någon av dem. Ingen har granskat ett tillägg som installerats på det här sättet, så Navigator frågar innan det
installeras.

## Från kommandoraden

Kommandot `nav plugin` gör samma sak utan att öppna Navigator:

```
nav plugin list                    varje tillägg och dess tillstånd
nav plugin search WORDS            katalogens tillägg med de orden (--category ID: av ett slag)
nav plugin install NAME            ett tillägg från katalogen (NAME==VERSION för en viss utgåva)
nav plugin install FILE.whl        ett tillägg från en fil eller en https://-adress, efter en fråga
nav plugin update                  nyare utgåvor av det som katalogen installerade
nav plugin disable NAME            och enable
nav plugin remove NAME             --purge tar även bort dess inställningar, tabeller och filer
nav plugin info NAME               vad tillägget säger om sig självt, och var det finns
```

`nav --no-plugins` startar Navigator utan något tillägg, vilket hjälper när ett tillägg hindrar Navigator från att
fungera.

## Var tillägg förvaras

Navigator förvarar de tillägg det installerar i `~/.local/share/navigator/plugins/` (under `$XDG_DATA_HOME` när den är
satt), och ett tilläggs egna filer i `~/.local/share/navigator/plugin-data/`. Navigator läser inte in något tillägg
från en katalog som en annan användare kan ändra. Ett tilläggs hjälpsidor listas på innehållssidan i den här hjälpen,
under *Insticksprogram*.
