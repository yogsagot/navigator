# Inställningar

*Alternativ > Inställningar* samlar alla inställningar på femton sidor. `Ctrl+PgUp` och `Ctrl+PgDn` byter sida;
alternativen under *Alternativ > Konfiguration* och *Alternativ > Filhanterare* öppnar dialogrutan på sin egen sida.
Låter du musen vila på ett alternativ visas vad det gör.

*OK* tillämpar ändringarna direkt och skriver dem till `navigator.ini`. *Avbryt* kastar dem.

![Dialogrutan Inställningar på sidan Bekräftelser, med sidornas flikar längs överkanten](shots/settings.svg)

## System

![Dialogrutan Inställningar på sidan System: alternativen, den temporära katalogen, vad som händer vid ett oväntat fel, frysningsrapporten och root-åtkomst](shots/settings-system.svg)

- *Intern redigerare* och *Intern visare*: `F4` och `F3` använder Navigators egen redigerare och visare. Avstängda
  kör de programmet som anges i `$EDITOR` och `$PAGER`.
- *Använd systemets urklipp*: kopiera till och klistra in från skrivbordets urklipp. Avstängt har Navigator ett eget
  urklipp.
- *Visa dolda filer*: en ny panel visar dolda filer. `Ctrl+H` växlar för en panel.
- *Synka efter kopiering*: varje kopierad fil skrivs ända ut till disken innan den räknas som klar.
- *Använd intern terminal*: `Ctrl+O` visar konsolen inuti Navigator. Avstängt lämnas hela terminalen över till
  skalet.
- *Kommandofönster zoomade* och *Kommandofönster modala*: hur ett kommando som körs i ett eget fönster öppnas.
- *Temporär katalog*: var temporära filer hamnar. Tomt betyder `$TMPDIR`.
- *Oväntade fel*: ett oväntat fel visar antingen ett meddelande med detaljerna, eller avslutar Navigator och
  skriver ut dem.
- *Rapportera frysning efter*: hur många sekunder Navigator får sluta svara innan orsaken skrivs till
  `errors.log`.
- *Root-åtkomst*: hur ett steg som nekades behörighet kan göras om som root: genom `sudo`, genom `pkexec`, eller
  aldrig.
- *Håll root öppet*: hur många minuter root-åtkomsten förblir öppen efter senaste användningen. Se
  [Arbeta som root](as-root.md).

## Start

![Dialogrutan Inställningar på sidan Start: alternativen för start och avslutning](shots/settings-startup.svg)

- *Kör användarmenyn automatiskt*: användarmenyn (`F2`) öppnas när Navigator startar.
- *Rensa historik*: historikposter som inte är fästa tas bort vid varje start.
- *Avsluta efter en inaktiv timme*: Navigator avslutas efter en timme utan tangenttryckning eller klick.
- *Spara skrivbordet automatiskt*: fönstren sparas när du avslutar och återställs vid nästa start.
- *Behåll katalog*: den aktiva panelen behåller sin katalog efter ett kommando, och i ett återställt skrivbord.

## Gränssnitt

![Dialogrutan Inställningar på sidan Gränssnitt: skärmens alternativ, historikstorlek och tipsfördröjning, samt språk, färger, glyfer, markeringar, riktning, flikar och fönsterlist](shots/settings-interface.svg)

- *Klocka*, *Dölj menyrad*, *Dölj statusrad*: klockan på menyraden, själva menyraden tills `F10`, och
  tangentraden på nedersta raden.
- *ESC för användarskärm*: `Esc` på en tom kommandorad visar konsolen fram till nästa tangent.
- *Dölj kommandorad* och *Dölj kommandorad automatiskt*: dölj kommandoraden alltid, eller medan den är tom.
- *Blockmarkör vid infogning*: en blockformad markör på kommandoraden.
- *Spara redigerarens läge* och *Spara visarens läge*: en fil öppnas igen i det fönster, och på det ställe, där
  den lämnades.
- *Spara redigeringshistorik*, *Spara visningshistorik*, *Spara kataloger*: behåll listorna som `Alt+PgUp`,
  `Alt+PgDn` och `Alt+Backspace` visar.
- *Historikstorlek*: hur många poster varje historiklista behåller.
- *Tipsfördröjning (ms)*: hur länge musen ska vila innan ett verktygstips visas; 0 för inget.
- *Språk*: språket i bildtexter och meddelanden.
- *Färger*: hur många färger som skickas till terminalen.
- *Glyfer*: vilka tecken terminalens typsnitt antas ha: ren ASCII, Unicode eller en Nerd Fonts ikoner.
- *Dämpa bakom dialoger*: det som ligger bakom en dialogruta ritas blekt.
- *Markeringar*: hur kryssrutor och alternativknappar ritas.
- *Textriktning*: vänster till höger, höger till vänster, eller som språket läses.
- *Flikar*: var den här dialogrutan visar sina flikar.
- *Fönsterlist*: om de öppna fönstren listas på menyraden, med nummer eller med sina titlar.

## Bekräftelser

Varje kryssruta får Navigator att fråga före åtgärden: radera en fil, radera flera, radera en katalog som inte är
tom, radera skrivskyddade filer, skapa en katalog som en kopiering anger, ett dra-och-släpp, avsluta, spara i
redigeraren, ta bort ett bokmärke, och stänga ett kommandofönster vars kommando fortfarande körs.

## Skärmsläckare

![Dialogrutan Inställningar på sidan Skärmsläckare: de valda och tillgängliga skärmsläckarna, och tiden innan en startar](shots/settings-savers.svg)

En skärmsläckare tar över skärmen efter en tid utan tangenttryckning eller klick.

- *Valda* skärmsläckare turas om. *Lägg till* flyttar in en från *Tillgängliga*, och *Ta bort* tar ut den.
- *Tid* är hur länge det ska dröja, eller *Aldrig*.
- *Använd musen för skärmsläckare*: flyttas pekaren till det övre högra hörnet startar en skärmsläckare genast;
  medan den är i det nedre högra hörnet startar ingen.

## Land

![Dialogrutan Inställningar på sidan Land: datumformatet, tiden, veckans första dag, kalendern och ett exempel](shots/settings-country.svg)

- *Datumformat*: i vilken ordning datum skrivs, eller *Anpassat* med formatet utskrivet på raden *Anpassat format*.
- *Tid*: en 12-timmars eller en 24-timmars klocka.
- *Veckan börjar*: veckans första dag i kalendrar.
- *Kalendersystem* och *Kalendervy*: vilken kalender fönstret Kalender visar, och om den står bredvid den
  gregorianska.

*Exempel* visar ett datum och en tid skrivna som valts.

## Redigerare/visare

![Dialogrutan Inställningar på sidan Redigerare/visare: redigerarens alternativ, visarens, marginalerna, tabbstorleken, radslutet och reservkodningen](shots/settings-editor-viewer.svg)

Det som ett nytt redigerar- eller visarfönster börjar med. De flesta av redigerarens alternativ kan växlas för ett
enskilt fönster från dess meny *Alternativ*.

Redigerarens alternativ:

- *Skapa säkerhetskopior*: när du sparar med `F2` behålls den gamla filen som `NAME.bak`.
- *Backstegsindrag*: `Backspace` bland de inledande blankstegen går tillbaka till indraget på en rad ovanför.
- *Autoparenteser*: när du skriver `(`, `{` eller `[` skrivs även motsvarande tecken.
- *Autoindrag*: `Enter` drar in den nya raden som raden ovanför.
- *Autoradbrytning* och *Justera vid radbrytning*: en rad som skrivs förbi högermarginalen bryts, och raden som
  blir kvar breddas ut till marginalen.
- *Vertikala block*: block markeras som kolumner.
- *Optimal fyllning*: blanksteg som når ett tabbstopp skrivs som en tabb.
- *Markera rad* och *Markera kolumn*: markörens rad och kolumn framhävs.
- *Bestående block*: blocket förblir markerat när markören flyttas. *Skriv över block*, med det avstängt: det du
  skriver eller klistrar in ersätter blocket.
- *Lås fil*: redigeraren håller ett lås på sin fil som andra program kan se.
- *Tabbtangent infogar tabbar*: `Tab` infogar ett tabbtecken, inte blanksteg.
- *Radnummer*: raderna numreras längs vänsterkanten.
- *Språkserver*: en ny redigerare öppnar sin text i den [språkserver](editor.md#språkservrar) som `lsp.ini`
  anger för den. Avstängt som standard, eftersom det startar ett program.
- *Alternativfält*: den nedre ramen visar fönstrets alternativ, och ett klick växlar ett av dem.

Visarens alternativ: *Hexläge* öppnar filer hexadecimalt, *Bryt rader* bryter långa rader, och *Alternativfält*
fungerar som redigerarens.

- *Vänstermarginal*, *Högermarginal*, *Stycke*: marginalerna för [styckeformatering](editor.md#marginaler).
- *Tabbstorlek*: bredden på en tabb.
- *Radslut (redigerare)*: det radslut en ny fil får.
- *Reservkodning*: vad redigeraren läser en fil som när den inte är UTF-8.

## Visartyper

![Dialogrutan Inställningar på sidan Visartyper: varje sorts fil som F3 visar särskilt, med en kryssruta för att slå på den och dess filmasker](shots/settings-viewer-types.svg)

Vilka filer `F3` visar som något annat än sin text: Markdown, reStructuredText och HTML som en sida, PDF som sin
text, bilder som bilder, CSV och TSV som en tabell, och strukturerade filer (JSON, YAML, TOML, XML) som ett träd.
Var och en har en kryssruta för att slå på den och en rad med [filmasker](panels.md#filmasker) som anger vilka
filer den gäller. *SQLite-databaser* är masken för filer som ska öppnas som en databas.

## Filpaneler

![Dialogrutan Inställningar på sidan Filpaneler: panelernas beteende- och visningsalternativ, högerknappen och att komma ihåg kataloginställningar](shots/settings-file-manager.svg)

Beteende:

- *Byt katalog automatiskt*: panelen följer markören i trädet bredvid den.
- *Dra-och-släpp från kolumner*: filer kan dras ut ur en panel med musen.
- *Pip efter kopiering*: terminalens klocka ringer när en kopiering är klar.
- *ENTER öppnar arkiv*: `Enter` på ett arkiv går in i det som i en katalog.
- *ENTER monterar skivavbilder*: `Enter` på en `.iso`- eller `.img`-fil monterar den och öppnar den.
- *MELLANSLAG växlar markering*, *DEL raderar fil(er)*, *BS - till överordnad katalog*: dessa tangenter verkar på
  panelen medan kommandoraden är tom.
- *Använd ←/→-tangenter*: pilarna, `Home` och `End` redigerar en kommandorad som innehåller text. Avstängt gör de
  det med `Shift`.
- *Uppdatera paneler automatiskt*: en panel läser om sin katalog när den ändras på disken.
- *F8 flyttar till papperskorgen*: `F8` flyttar filer till Papperskorgen i stället för att radera dem.
- *Övriga filer till skrivbordet*: `Enter` på en fil utan något program angivet för den öppnar den i skrivbordets
  program.
- *Till senaste markörposition*: när du kommer tillbaka till en katalog hamnar markören där den lämnades.
- *Millerkolumnbredd*: bredden på en kolumn i Miller-vyn.

Visning:

- *Kolumnrubriker*: en rubrikrad ovanför kolumnerna.
- *Info-avdelare*: en linje ovanför summorna under listningen.
- *Markeringstecken* och *Tecken*: en markerad fil märks ut med ett tecken, och vilket tecken.
- *Rad med länkmål*: en rad under panelen visar vart en symbolisk länk pekar.
- *Alternativflaggor*: den nedre ramen visar panelens alternativ, och ett klick växlar ett av dem.
- *Git-status*: i ett git-arbetsträd varje fils status, och grenen i titeln.

*Högerknapp* väljer vad musens högra knapp gör i en panel: öppnar snabbmenyn eller markerar filer.
*Kom ihåg kataloginställningar* väljer vilka kataloger som behåller sin egen sorteringsordning, vy, kolumner och
filmask.

## Infopanel

![Dialogrutan Inställningar på sidan Infopanel: raderna som informationspanelen visar, alla ikryssade](shots/settings-drive-info.svg)

Vilka rader informationspanelen (`Ctrl+L`) visar: katalogens namn, dess summor, filen under markören,
mediedetaljer, volymens storlek, lediga utrymme och etikett, datorns minne, och katalogens informationsfil.

## Panelstandard

![Dialogrutan Inställningar på sidan Panelstandard: sorteringsordningen, raderna under listningen, vänster panel och panelläget](shots/settings-panel-defaults.svg)

Hur panelerna i en ny filhanterare börjar.

- *Sortering* och *Omvänd ordning*: den ordning filerna listas i.
- *Katalogstorlek*: varje katalogs storlek räknas ut och visas.
- *Aktuell fil*, *Markerade filer*, *Summor*, *Ledigt utrymme*: raderna under listningen.
- *Färga filer*: filer färgas efter sin typ.
- *Körbara först* och *Arkiv först*: de filerna listas före de andra.
- *Vänster panel i ny filhanterare blir*: en filpanel, informationspanelen, ett träd eller ingenting.
- *Panelläge*: den enkla, detaljerade eller listvyn.

## Kolumner

![Dialogrutan Inställningar på sidan Kolumner: kolumnerna för disken, för en filsökning och för ett arkiv](shots/settings-column-defaults.svg)

Vilka kolumner en panel visar i sin detaljerade vy, inställt separat för tre sorters listningar. `Alt+K` ändrar
dem för en panel; se [Kolumninställningar](panels.md#kolumninställningar).

- *Disk*: en katalog på disken eller en server. Kolumnerna är *Storlek*, *Attribut*, *Länkar* (hur många namn filen
  har), *Ägare* och *Datum*.
- *Filsökning*: listningen som [Sök fil](panels.md#sök-fil) fyller en panel med. Samma kolumner.
- *Arkiv*: inuti ett arkiv. *Originalstorlek*, *Packad storlek*, *Kvot* (hur mycket det packades), *Attribut*,
  *Ägare* och *Datum*.

## Färgning

![Dialogrutan Inställningar på sidan Färgning: filmaskerna för de fem grupper som panelerna färgar](shots/settings-highlight-groups.svg)

[Filmaskerna](panels.md#filmasker) för de fem grupper som panelerna färgar: *Bilder*, *Ljud och video*,
*Dokument*, *Källkod* och *Temporära filer*. En fil som matchar en grupps mask listas i gruppens färg så länge
*Färga filer* är ikryssat för panelen. Själva färgerna är temats och ändras under *Alternativ > Färger*
([Färger](customizing.md#färger)).

Dessa grupper färgar namnen i panelerna; vilka färger texten inuti en fil får i visaren och redigeraren ställs in
i `highlight.ini` ([Syntaxfärgning](editor.md#syntaxfärgning)).

## Kommunikation

![Dialogrutan Inställningar på sidan Kommunikation: anslutningarnas tidsinställningar, hämtade filer, skrivbordsintegration, ssh-alternativ och aviseringar](shots/settings-remote.svg)

- *Keep-alive var*: hur ofta ett meddelande skickas för att hålla en anslutning till en server öppen.
- *Anslutning väntar*: hur länge det väntas på att en server ska svara.
- *Stäng en inaktiv anslutning*: hur länge en oanvänd anslutning förblir öppen.
- *Leta efter ändringar var*: hur ofta en servers katalog kontrolleras efter ändringar.
- *En hämtad fil ett program ändrat går tillbaka*: om en sådan fil laddas upp igen: efter fråga, alltid eller
  aldrig.
- *Skrivbordsintegration*: vilket skrivbords tjänster som används för volymer, länkar och att öppna filer.
- *Fjärrskalets ssh-alternativ*: ord som läggs till `ssh`-kommandot för varje fjärrskal.
- *Meddela när en lång åtgärd slutar obevakad*: hur skrivbordet får veta att en lång åtgärd har avslutats medan
  terminalen låg i bakgrunden.

## Verktyg

![Dialogrutan Inställningar på sidan Verktyg: age-identitetsfilerna, och hur ofta processlistan, tjänsterna och systemmonitorn läser](shots/settings-tools.svg)

- *Age-identitetsfiler*: nyckelfilerna som `age` dekrypterar med.
- *Processlistan läser var*, *Tjänster läser var*, *Systemmonitorn läser var*: hur ofta de fönstren uppdateras.
- *Tjänsthanterare*: vilken tjänsthanterare fönstret Tjänster talar med.
- *Journalrader F3 visar först*: hur mycket av en tjänsts logg `F3` öppnar med.
