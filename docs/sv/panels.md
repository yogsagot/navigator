# Paneler

Filhanteraren visar två paneler sida vid sida, som var och en listar filerna i en katalog. En av dem är aktiv:
den har markörraden, och kommandon arbetar med dess filer och föreslår oftast den andra panelens katalog som
platsen där resultatet ska hamna.

![En panel: först kataloger, sedan filer med sina storlekar, och tre rader om filen under markören](shots/panel.svg)

## Förflyttning

| Tangent | Vad den gör |
|---|---|
| `Tab` | Byter till den andra panelen |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Flyttar markören |
| `Enter` | Går in i en katalog eller ett arkiv, kör ett program eller öppnar en fil |
| `Backspace`, `Ctrl+PgUp` | Går till den överordnade katalogen |
| `Ctrl+\` | Går till rotkatalogen |
| `Ctrl+R` | Läser in katalogen igen |
| `Alt+Backspace` | Listar katalogerna du har besökt |
| `Alt+=` | Visar samma katalog i den andra panelen |
| `Ctrl+U` | Byter plats på de två panelerna |

Bokstäver du skriver hamnar på kommandoraden under panelerna; se [kommandoraden](console.md).

En panel läser in sin katalog igen av sig själv när något ändras i den.

## Vyer

`Ctrl+Y` växlar mellan tre vyer av en panel:

![En panel i den detaljerade vyn: namn, storlek, attribut och datum för varje fil i kolumner](shots/panel-detailed.svg)

- *Enkel*: namn och storlekar.
- *Detaljerad*: namn med storlek, attribut, ägare och datum i kolumner. `Alt+K` väljer kolumnerna.
- *Lista*: bara namn, i flera kolumner.

I den enkla och den detaljerade vyn rullar `Left` och `Right` långa namn. I den detaljerade vyn sorterar ett
klick på en kolumns rubrik efter den kolumnen, och ett andra klick vänder på ordningen.

`Ctrl+H` visar eller döljer dolda filer, och `Alt+I` visar eller döljer raderna under listan.

## Sortering

`Alt+B` väljer en panels ordning: efter namn, filtillägg, storlek, tid, attribut, ägare eller typ, i endera
riktningen, eller osorterat. Kataloger listas före filer.

## Markera filer

Kommandon arbetar med de markerade filerna, eller med filen under markören när ingen är markerad.

| Tangent | Vad den gör |
|---|---|
| `Ins`, eller `Space` när kommandoraden är tom | Markerar eller avmarkerar filen och flyttar nedåt |
| `Gray +` | Markerar filerna som matchar en mask |
| `Gray -` | Avmarkerar filerna som matchar en mask |
| `Gray *` | Vänder på markeringen |
| `Ctrl+A` | Markerar allt |

Med musen markerar mittenknappen en fil, och att dra med den markerar varje fil som passeras. `Shift` eller
`Ctrl` tillsammans med ett vänsterklick markerar från markören till den klickade filen.

Raderna under listan visar hur många filer som är markerade och deras sammanlagda storlek.

## Snabbsökning

`Ctrl+S` startar en sökning på namn: skriv de första bokstäverna så går markören till det första namnet som
börjar med dem. `Ctrl+S` igen går till nästa. `Esc` avslutar sökningen; alla andra tangenter avslutar den och gör
det de brukar göra, så `Enter` går direkt in i den hittade katalogen.

## Kopiera via urklipp

`Ctrl+C` kopierar markeringen och `Ctrl+X` klipper ut den; `Ctrl+V` i en annan katalog klistrar in filerna där
och frågar som [Kopiera och flytta](file-operations.md#kopiera-och-flytta) gör. `Esc` glömmer filerna. De här
tangenterna verkar på panelen så länge kommandoraden är tom.

## Den andra sidan

Den sida som inte är aktiv kan visa något annat i panelens ställe:

| Tangent | Vad den visar |
|---|---|
| `Ctrl+T` | Ett katalogträd |
| `Ctrl+Q` | En snabbvisning av filen under markören |
| `Ctrl+L` | [Information](#informationspanelen) om katalogen, disken och filen under markören |

Samma tangent sätter tillbaka panelen. `Ctrl+F1` och `Ctrl+F2` döljer den vänstra och den högra sidan, `Ctrl+P`
döljer den sida som inte är aktiv, och `Alt+Left` och `Alt+Right` flyttar avdelaren mellan sidorna.

`Alt+F12` växlar till Miller-kolumner: en rad smala kolumner, en för varje katalog på vägen, med en förhandsvisning
av det som är under markören.

![Miller-kolumner: katalogen src, katalogen navkit i den med widget.py under markören, och början av texten i widget.py](shots/miller.svg)

## Informationspanelen

`Ctrl+L` visar information om den aktiva panelen i den andra panelens ställe, och `Ctrl+L` igen sätter tillbaka
panelen. Den följer den aktiva panelen när du flyttar dig:

![Informationspanelen: katalogen och dess summor, filen under markören med typ, storlek, tider, attribut, ägare och länkar, diskens storlek, lediga utrymme och etikett, och minnet](shots/info-panel.svg)

- katalogens namn, och hur många filer den innehåller och deras storlek;
- filen under markören: dess typ, storlek, tider, attribut, ägare, antal länkar och inod. En bild, ett ljud, en
  video, en PDF och ett program får mer: storlek i bildpunkter, längd, strömmar, sidor eller de bibliotek ett
  program behöver. Det som ett ljud eller en video får kräver FFmpegs `ffprobe`;
- filsystemet katalogen ligger på: dess storlek, det lediga utrymmet och dess enhet eller etikett. På en server
  servern och hur anslutningen görs; i ett arkiv arkivet;
- datorns minne, hur mycket program ännu kan använda och hur mycket Navigator själv tar;
- katalogens informationsfil, `DirInfo` eller `File_ID.DIZ`, när det finns en.

När det finns mer än som får plats flyttar `Tab` tangentbordet in i den så att du kan rulla med pilarna, `PgUp`
och `PgDn`; mushjulet rullar den också. Sidan [Infopanel](settings.md#infopanel) i inställningarna väljer vilka
rader som visas.

## Fler än en filhanterare

`Ctrl+F3` öppnar ännu ett filhanterarfönster. Se [Fönster](windows.md) om hur du flyttar dig mellan fönster.

## Filmasker

Flera dialogrutor tar en filmask. En mask är ett eller flera mönster åtskilda med `;`, där `*` står för vilken text
som helst och `?` för ett godtyckligt tecken. Ett mönster som börjar med `-` utesluter det det matchar, och det
sista mönstret som matchar ett namn avgör: `*;-*.bak` är alla filer utom säkerhetskopior.

## Panelalternativ

`Alt+S`, eller *Panel > Panelinställningar*, anger hur den aktiva panelen listar sina filer. Samma val för varje
ny panel finns på sidan *Panelstandard* i [inställningarna](settings.md#panelstandard).

- *Sortera efter* väljer ordningen: efter namn, filtillägg, storlek, tid, attribut, ägare eller typ, eller
  osorterat. *Omvänd ordning* vänder på den.
- *Katalogstorlek* räknar ut storleken på varje katalog och visar den.
- *Aktuell fil*, *Markerade filer*, *Summor* och *Ledigt utrymme* väljer raderna som visas under listan.
- *Färga filer* färgar filer efter deras typ.
- *Körbara först* och *Arkiv först* listar de filerna före de andra.
- *Filmask* begränsar panelen till filerna som matchar en [mask](#filmasker).

## Filter

`Alt+Del`, eller *Panel > Markering > Avancerat filter*, väljer vilka filer panelen visar utifrån deras
filtillägg. Dialogrutan listar `*` och en mask för varje filtillägg som finns i katalogen.

![Dialogrutan Filter: en mask för varje filtillägg i katalogen, två av dem markerade](shots/filter.svg)

- `Space` eller `Ins` markerar en mask och flyttar till nästa. `+` markerar alla, `-` ingen, och `*` vänder på
  markeringen.
- *Visa* får panelen att visa de markerade maskerna, eller den under markören när ingen är markerad.
- *Dölj* får panelen att utelämna dem.
- *Stäng* stänger dialogrutan. Den förblir öppen efter *Visa* och *Dölj*, så att du kan fortsätta välja.

Om du väljer `*` visas allt igen.

## Sök fil

`Alt+F7`, eller *Fil > Sök*, söker efter filer på namn och på innehåll.

![Dialogrutan Sök fil: en filmask, texten att söka efter, alternativ och omfång](shots/find-file.svg)

- *Filmask* anger vilka namn som ska sökas. Ett enkelt ord utan `*` och utan punkt hittar alla namn som börjar
  med det.
- *Text att söka* begränsar sökningen till filer som innehåller texten. Lämna den tom för att söka bara på namn.

### Alternativ

- *Avancerad sökning* tillämpar även de begränsningar som ställts in med knappen *Avancerat*.
- *Skiftlägeskänslig* skiljer på stora och små bokstäver i texten.
- *Rekursiv sökning* söker även i underkatalogerna.
- *Hela ord* hoppar över text som är en del av ett längre ord.
- *Reguljärt uttryck* läser texten som ett reguljärt uttryck, som matchas över radgränser.

### Omfång

- *Hela disken* söker igenom hela disken som panelen ligger på.
- *Aktuell katalog* söker i panelens katalog.
- *Alla enheter* söker igenom alla diskar.

### Resultatet

De hittade filerna listas i panelen, med rubriken *Sök:* och masken. Där kan du visa, redigera, kopiera och ta
bort dem som alla andra filer; raden under panelen talar om vilken katalog var och en ligger i. `Enter` på `..`
går tillbaka till katalogen du sökte från.

### Avancerad sökning

Knappen *Avancerat* ställer in begränsningar som gäller medan *Avancerad sökning* är ikryssad:

- *Datum efter* och *Datum före* begränsar filerna efter när de ändrades. Datum skrivs år-månad-dag, till
  exempel `2026-01-31`.
- *Storlek större än* och *Storlek mindre än* begränsar dem efter storlek.
- *Typ* begränsar dem till körbara filer, symboliska länkar, dolda filer, skrivskyddade filer eller brutna länkar.

*Rensa alla* tar bort alla begränsningar.

### Ersätt i filer

`Alt+Shift+F7` öppnar samma dialogruta med ytterligare en rad, *Ersätt med*. Den hittar filerna på samma sätt och
ersätter texten i var och en av dem.

## Skapa en listfil

`Alt+L`, eller *Panel > Skapa listfil*, skriver namnen på de markerade filerna till en textfil.

![Dialogrutan Skapa listfil: listans namn, en åtgärd för varje fil och två alternativ](shots/make-list.svg)

- *Filnamn* är filen som ska skrivas. Om den redan finns får du frågan om den ska ersättas eller om listan ska
  läggas till i slutet av den.
- *Åtgärd* gör, när den är ifylld, listan till ett skript: en rad per fil, där filens namn sätts in i den text du
  anger. Flera rader per fil skiljs åt med `;`.
- *Spara sökvägar i listfilen* skriver varje fils hela sökväg, inte bara dess namn.
- *Avgör automatiskt om sökvägar behövs* skriver en sökväg bara för en fil som inte ligger i listfilens egen
  katalog.

I en åtgärd står följande för delar av varje fils namn:

| Du skriver | Det blir |
|---|---|
| `!` | Namnet utan filtillägg |
| `.!` | Filtillägget, med sin punkt |
| `!\` | Filens katalog, som slutar med `/` |
| `!/` | Filens katalog, utan avslutande `/` |
| `!!` | Ett `!` |

En åtgärd utan något av dessa får filens namn tillagt i slutet: `cp` blir `cp name`.

## Markera grupp

`Gray +` markerar de filer i panelen som matchar en [filmask](#filmasker), och `Gray -` avmarkerar dem. De finns
också som *Markera grupp* och *Avmarkera grupp* i menyn *Panel*.

![Dialogrutan Markera, med en filmask och alternativet Utom mask](shots/select-group.svg)

*Utom mask* vänder på masken: de filer som den inte matchar markeras eller avmarkeras.

## Kolumninställningar

`Alt+K`, eller *Panel > Ställ in kolumner*, väljer vad den detaljerade vyn visar bredvid varje namn: *Storlek*,
*Attribut*, *Länkar*, *Ägare* och *Datum*.

![Dialogrutan Kolumninställningar, med Storlek och Datum ikryssade](shots/columns-setup.svg)

- *OK* visar de kolumner som är ikryssade.
- *Kort* visar bara namn.
- *Full* visar alla kolumner utom *Länkar*.

De kolumner en ny panel börjar med finns på sidan [Kolumner](settings.md#kolumner) i inställningarna.

## Hitta dubbletter

*Panel > Hitta dubbletter* letar under panelens katalog efter filer med samma innehåll och listar dem i panelen,
som en sökning gör.

![Dialogrutan Hitta dubbletter: en filmask för bilder, en minsta storlek och Sök i underkataloger ikryssad](shots/find-duplicates.svg)

- *Filmask* väljer vilka filer som jämförs.
- *Minsta storlek* utelämnar mindre filer.
- *Sök i underkataloger* letar även i katalogerna längre ned.

De grupper som slösar mest utrymme kommer först, och filerna i en grupp hålls samman hur panelen än är sorterad.
Inget markeras: markera de kopior du inte vill ha och radera dem med `F8`. Symboliska länkar hoppas över, och två
hårdlänkade namn på samma fil räknas inte som dubbletter.

## Kommando i panel

`Alt+Y`, eller *Panel > Kommando i panel*, kör ett skalkommando i panelens katalog och listar filerna det skriver
ut, ett filnamn per rad, som panelens innehåll. Det är till för kommandon som svarar på frågan ”vilka filer?”:

![Dialogrutan Kommando i panel med git ls-files --modified inskrivet](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

En kommandorad som börjar med `|` gör samma sak utan dialogrutan.

## Kataloghistorik

`Alt+BkSp`, eller *Panel > Kataloghistorik*, listar katalogerna som panelerna har besökt, den senaste först.
*Gå till* öppnar den under markören i den aktiva panelen, och *Ta bort post* tar bort den från listan.

![Dialogrutan Kataloghistorik: sju kataloger, den senast besökta först, och knapparna Gå till, Ta bort post och Avbryt](shots/directory-history.svg)

## Komma ihåg en katalog

*Panel > Kom ihåg för den här katalogen* sparar den sorteringsordning, den vy och den filmask som panelen visar
nu, och använder dem varje gång en panel visar den katalogen. *Även för dess underkataloger* visar alla kataloger
under den på samma sätt, om inte någon av dem är ihågkommen för sig själv.

*Lista över ihågkomna kataloger* visar de ihågkomna katalogerna. `Enter` går till en av dem, och `Del` glömmer den.
