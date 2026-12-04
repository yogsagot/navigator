# Filåtgärder

Kopiering, flyttning, länkning, delning och kodning arbetar på markeringen: de markerade filerna i den aktiva
panelen, eller filen under markören när inget är markerat. De flesta öppnar med den andra panelens katalog som
platsen där resultatet hamnar.

## Kopiera och flytta

`F5` kopierar markeringen och `F6` byter namn på den eller flyttar den. Båda öppnar samma dialogruta: en rad som
anger vart, kopieringslägena och fyra alternativ.

![Dialogrutan Kopiera: vart filerna ska kopieras, vad som ska göras med filer som redan finns där, och fyra alternativ](shots/copy.svg)

### Vart

Det du skriver på raden avgör vad som händer:

| Du skriver | Vad det betyder |
|---|---|
| En katalog som finns, eller ett namn som slutar på `/` | Filerna hamnar i den katalogen |
| Ett namn med `*` eller `?` | Varje fil får nytt namn enligt den masken, där den hamnar |
| Något annat namn, med en fil markerad | Filens nya namn |
| Något annat namn, med flera filer markerade | En katalog som skapas och kopieras till |

En mask tillämpas på namnet och tillägget var för sig: `*.bak` ger varje fil tillägget `bak`. En mask utan punkt
täcker hela namnet, så `*` behåller varje namn som det är.

`F10`, eller knappen *Träd*, väljer katalogen i ett träd. `Down` på raden öppnar historiken över platser du har
kopierat till tidigare.

### Vad som ska göras med filer som redan finns

| Läge | Vad det gör |
|---|---|
| *Skriv över alla befintliga filer* | Ersätter dem utan att fråga |
| *Lägg till i alla befintliga filer* | Lägger till varje fil i slutet av den som redan finns |
| *Fråga vid överskrivning* | Frågar för var och en. Svaret kan få gälla för alla återstående |
| *Hoppa över alla befintliga filer* | Lämnar dem orörda och kopierar de andra |
| *Uppdatera gamla filer* | Ersätter en fil bara när den som kopieras är nyare |

När den frågar låter *Byt namn* dig ge kopian ett annat namn i stället.

### Alternativ

- *Kontrollera ledigt diskutrymme* stoppar före kopieringen när målet har för lite utrymme.
- *Behåll attribut* behåller behörigheter, ägare och tider på kopiorna. Det som inte kunde behållas rapporteras;
  själva kopieringen lyckas ändå.
- *Följ symlänkar* kopierar det som en länk pekar på, inte själva länken.
- *Ta bort källor* tar bort originalen när de har kopierats, vilket gör kopieringen till en flyttning.

Läget och alternativen sparas tills du lämnar Navigator.

### Medan den pågår

Förloppsrutan visar hastigheten och återstående tid. *Bakgrund* skickar undan kopieringen så att du kan fortsätta
arbeta: en procentsats visas på menyraden, och ett klick på den tar tillbaka dialogrutan. Om kopieringen har en
fråga medan den är undanskickad visar procentsatsen ett `?` och väntar på dig. *Stoppa* frågar innan kopieringen
avbryts.

Filer som kopierades förlorar sin markering; filer som hoppades över behåller den.

`Ctrl+Z` tar tillbaka kopieringen; se [Ångra](#ångra).

## Skapa en katalog

`F7` skapar en katalog i den aktiva panelen. Skriv en sökväg som `a/b/c` för att skapa varje katalog på vägen,
eller flera namn åtskilda med `;` för att skapa flera.

![Dialogrutan Skapa katalog, med en rad för namnet](shots/make-directory.svg)

## Snabbt namnbyte

`Shift+F6`, eller *Fil > Namnbytesverktyg > Snabbt namnbyte*, frågar efter det nya namnet på filen under markören i
en liten dialogruta. Det byter namn på en fil där den ligger; för att flytta en fil, eller byta namn på flera med
en mask, använder du `F6`.

## Massnamnbyte

`Alt+A`, eller *Fil > Namnbytesverktyg > Massnamnbyte*, byter namn på de markerade filerna enligt ett mönster.
Listan i den nedre halvan visar varje nytt namn innan något görs, och raden under den säger vad som är fel när ett
namn inte kan användas: ett tomt namn, ett namn med `/` i, två filer som fått samma namn, eller ett namn som redan
är upptaget.

![Dialogrutan Massnamnbyte: maskerna, sök och ersätt, alternativen, räknaren och listan med gamla och nya namn](shots/multi-rename.svg)

Ett nytt namn skapas i tre steg.

**Maskerna.** *Namnmask* bygger namnet och *Tilläggsmask* tillägget. Text tas som den är, och en platshållare inom
hakparenteser ersätts:

| Platshållare | Står för |
|---|---|
| `[N]` | Det gamla namnet utan tillägg |
| `[N3]` | Dess tredje tecken |
| `[N2-5]` | Dess andra till femte tecken |
| `[N2-]` | Från det andra tecknet och framåt |
| `[N2,4]` | Fyra tecken från det andra |
| `[N-3-]` | De tre sista tecknen |
| `[E]` | Det gamla tillägget, beskuret på samma sätt |
| `[P]` | Namnet på katalogen som filen ligger i, beskuret på samma sätt |
| `[C]` | En räknare, från *Räknare*, *Steg* och *Siffror* |
| `[C10+5:3]` | En räknare som börjar på 10, ökar med 5 och har tre siffror: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Filens ändringsdatum och -tid |
| `[[]` `[]]` | Ett `[` och ett `]` |

En tom tilläggsmask lämnar namnet utan punkt.

**Sök och ersätt.** *Sök efter* och *Ersätt med* arbetar på hela namnet som maskerna skapade.

- *Reguljärt uttryck* tolkar sökningen som ett reguljärt uttryck; ersättningen kan då använda `\1` för en grupp.
- *Skiftlägeskänslig* skiljer på versaler och gemener.
- *Bara första träffen* ersätter en träff i varje namn, inte alla.

**Skiftläge.** *Oförändrat*, *gemener*, *VERSALER*, *Ord Med Versal* eller *Bara första*.

*Städa upp namn* reparerar namnen före de tre stegen: byte som inte är UTF-8 läses i den *Teckentabell* du väljer,
styrtecken blir `_`, och namn i en katalog som bara skiljer sig i skiftläge numreras.

En fil vars namn blir detsamma lämnas orörd. Namn som byter plats mellan filerna, `a` till `b` och `b` till `a`,
får rätt nya namn.

### Namn som behöver städas upp

*Fil > Namnbytesverktyg > Markera dåliga namn* markerar varje fil i panelen vars namn *Städa upp namn* skulle
ändra: ett namn som inte är giltig UTF-8, ett som är skrivet i en dekomponerad Unicode-form, ett med ett
styrtecken i, och namn som bara skiljer sig från ett annat i versaler. `Alt+A` med *Städa upp namn* ikryssat byter
sedan namn på dem.

## Ta bort

`F8`, eller `Del` med en tom kommandorad, tar bort markeringen efter att ha frågat. `Shift+F8`, `Shift+Del` eller
*Fil > Ta bort en fil* tar bort filen under markören oavsett vad som är markerat.

![Dialogrutan Ta bort som frågar om en fil ska tas bort, med alternativet Rekursiv borttagning](shots/erase.svg)

- *Rekursiv borttagning* tar bort kataloger med allt innehåll utan att fråga om var och en.
- *Flytta till papperskorgen* visas när [Papperskorgen](drives.md#papperskorgen) används. Utan kryss tas filerna bort
  för gott.

Utan *Rekursiv borttagning* får du frågor om en katalog som inte är tom och om filer du inte kan skriva till; varje
fråga kan besvaras för alla återstående. Vilka frågor som ställs över huvud taget ställs in på sidan
[Bekräftelser](settings.md#bekräftelser) i inställningarna.

En lång borttagning kan skickas till bakgrunden, precis som en kopiering.

## Ångra

`Ctrl+Z`, eller *Fil > Ångra filåtgärd*, tar tillbaka den senaste filåtgärden, och ett nytt tryck den före, upp
till femtio. Den säger vad den tänker göra och frågar först.

| Åtgärd | Vad Ångra gör |
|---|---|
| En kopiering, `F5` eller en inklistring | Tar bort det som kopieringen skapade, men bara de filer som inget har ändrat sedan dess: till papperskorgen på disken, för gott på andra ställen |
| En flyttning, `F6` eller klipp ut och klistra in | Flyttar tillbaka filerna |
| Ett namnbyte, `F6`, `Alt+F6`, `Shift+F6` eller `Alt+A` | Ger tillbaka de gamla namnen |
| Borttagning till [Papperskorgen](drives.md#papperskorgen) | Återställer filerna från papperskorgen |
| Den nya katalogen från `F7` | Tar bort den, om den fortfarande är tom |

En fil som en kopiering eller flyttning ersatte är borta för gott, och frågan säger hur många det var. Borttagning
för gott, attribut och länkar kan inte tas tillbaka, inte heller en kopiering eller flyttning in i eller ut ur ett
arkiv. Listan över åtgärder finns kvar tills Navigator avslutas och delas av alla filhanterarfönster. Medan
kommandoraden innehåller text lämnas `Ctrl+Z` åt kommandoraden.

## Filattribut

`Alt+E` ändrar attributen för markeringen. Bara det du ändrar tillämpas, så filer som skiljer sig på andra sätt
behåller sina skillnader. *Rekursivt* tillämpar ändringen även på allt inuti katalogerna.

![Dialogrutan Filattribut på sidan Läge: behörighetsbitarna, det oktala läget, användaren, gruppen och datumet](shots/file-attributes.svg)

- *Läge* har behörigheterna: ett rutnät med läsa, skriva och köra för ägaren, gruppen och övriga, detsamma som ett
  oktalt tal, ägare och grupp, samt datum och tid. I rutnätet kryssar `R`, `W` och `X` en hel rad.
- *ACL* listar åtkomstkontrollposterna utöver läget, och lägger till, redigerar och tar bort dem.
- *Xattrs* listar de utökade attributen.
- *Flaggor* har filsystemets flaggor, som oföränderlig och endast tillägg.

En ruta som visar `?` betyder att filerna skiljer sig där; lämna den orörd för att behålla varje fil som den är.

### ACL-poster

*Lägg till* och *Redigera* på sidan *ACL* öppnar en post. *Typ* anger om den gäller en användare eller en grupp,
*Namn* väljer vilken, och *Behörigheter* är *Läsa*, *Skriva* och *Köra*. *Standard, ärvs av nya filer* gör den till
en standardpost för en katalog: det som skapas inuti katalogen ärver den.

### Utökade attribut

*Lägg till* och *Redigera* på sidan *Xattrs* öppnar ett attribut, dess *Namn* och dess *Värde*. Ett värde är text,
eller `0x` följt av hexadecimala siffror, eller `0s` följt av base64. Citattecken runt ett värde behåller det som
text.

## Länkar

`Shift+F5` skapar länkar till markeringen i den katalog du anger.

![Dialogrutan Skapa länk: vart länken ska, symbolisk eller hård, och alternativet Relativ länk](shots/links.svg)

- *Symbolisk länk* skapar en liten fil som innehåller originalets sökväg. Den kan peka på en katalog, och till en
  annan disk.
- *Hårdlänk* ger en fil ett andra namn. Det fungerar bara för filer, och bara på samma filsystem.
- *Relativ länk* skriver sökvägen relativt till länken, så att länken och originalet kan flyttas tillsammans. Det
  gäller bara symboliska länkar.

*Fil > Länkar* har mer: redigera vart en länk pekar, göra länkar relativa eller absoluta, markera trasiga länkar,
och visa alla namn som en hårdlänkad fil har.

### Ändra vart länkar pekar

*Fil > Länkar > Redigera länkmål* ändrar de markerade symboliska länkarna.

- Med en länk markerad innehåller en rad dess mål som du kan redigera. *Relativ länk* skriver det nya målet
  relativt till länken.
- Med flera ändrar *Sök efter* och *Ersätt med* samma del av varje mål, vilket är vad ett träd som har flyttats
  behöver.

*Gör relativ* och *Gör absolut* skriver om varje markerad länks mål på det andra sättet, så att det når samma fil.
*Markera trasiga länkar* markerar varje länk i panelen som inte pekar någonstans: de som är märkta med `!` i
listningen när den inte visar ikoner.

### Alla namn på en fil

En fil med hårdlänkar har flera namn, kanske i olika kataloger. *Fil > Länkar > Visa hårdlänkar* hittar alla namn
som filen under markören har på sitt filsystem och listar dem i panelen, så som [Sök fil](panels.md#sök-fil)
listar det den hittade; `Enter` på `..` går tillbaka. Kataloger du inte får läsa hoppas över, så färre namn än
filen har kan hittas. Kolumnen *Links* i den detaljerade vyn visar hur många namn en fil har.

## Dela och sammanfoga

*Fil > Dela/sammanfoga* arbetar på filen under markören, och filens namn avgör vilket av de två den gör.

### Dela

En vanlig fil delas i delar med namnen `NAME.001`, `NAME.002` och så vidare, i den katalog du anger.

![Dialogrutan Dela fil: vart delarna ska, storleken på en del och alternativet för kontrollsummefil](shots/split.svg)

- *Delstorlek* är storleken på varje del: ett antal byte, eller ett tal följt av `K`, `M` eller `G`, som `100M`
  eller `1.44M`.
- *Skriv kontrollsummefil (.crc)* skriver även `NAME.crc`, som innehåller filens namn, storlek och kontrollsumma.
  Med den kan den sammanfogade filen kontrolleras.

En fil som inte är större än en del delas inte. Total Commander, Double Commander och 7-Zip kan sammanfoga dessa
delar.

### Sammanfoga

På en del (`NAME.001`) eller på en uppsättnings `NAME.crc` sätter kommandot ihop filen igen i den katalog du
anger. Den läser delarna i ordning tills en saknas. Med en `.crc`-fil kontrollerar den även resultatet; om
kontrollsumman inte stämmer behålls filen och du får veta det.

## UU-kodning och avkodning

UU-kodning gör om vilken fil som helst till ren text som kan skickas dit där bara text är tillåten.

### Kodning

`Ctrl+F7` kodar filen under markören till `NAME.uue`. En stor fil skrivs i avsnitt, en fil vardera.

![Dialogrutan UU-koda: filen som ska skrivas, prefixen, kontrollnivån, rader per avsnitt och radsluten](shots/uu-encode.svg)

- *Prefix* lägger till rader före datan: filens datum och tid, den teckentabell som används, och statistik.
- *Kontrollnivå* lägger till kontrollsummor så att skador kan upptäckas vid avkodning: ingen, för hela filen, för
  varje avsnitt, för varje rad, eller den 64-bitars.
- *Rader per avsnitt* är hur många rader data som går in i ett avsnitt.
- *Målfilsformat* väljer hur raderna slutar: som på DOS, eller som på UNIX.

### Avkodning

`Ctrl+F8` avkodar filen under markören till den katalog du anger. En fil kan innehålla flera kodade filer och deras
avsnitt i valfri ordning.

- *Kontrollera befintliga filer* frågar innan en fil som redan finns ersätts.
- *Visa felmeddelanden* visar varje fel som hittas i datan.
- *Spara trasiga filer* skriver en fil även när dess data var skadad.

## Kontrollsummor

En kontrollsummelista innehåller en sammanfattning (digest) av varje fil, så att filerna senare kan kontrolleras
för skador eller ändringar.

![Dialogrutan Beräkna kontrollsummor: fem algoritmer, en lista eller en lista per fil, och listans namn](shots/checksums.svg)

*Fil > Kodning > Kontrollsummor > Beräkna* beräknar hashvärden för de markerade filerna, och allt inuti en markerad
katalog.

- *Algoritm* är *MD5*, *SHA-1*, *SHA-256*, *SHA-512* eller *BLAKE2b*.
- *En lista för alla filer* skriver en lista, med namnet på raden *Listfil*. *Varje fil sin egen lista* skriver en
  lista bredvid varje fil.

*Verifiera* läser de markerade listorna, eller listan under markören, beräknar hashvärdena för filerna de nämner
igen och rapporterar hur många som stämde. Filer som inte stämde, eller som saknas, listas under *Problem*.

Listorna är sådana som `md5sum`, `sha256sum` och deras släktingar skriver och kontrollerar, så båda sidor kan
verifiera den andras. En listas algoritm avgörs av dess namn, som `.sha256sum`, `.sha256` eller `SHA256SUMS`, och
annars av längden på dess sammanfattningar.

## Kryptering

*Fil > Kodning > Kryptering* krypterar och dekrypterar filer med GnuPG (`gpg`) eller `age`. Ett program som inte är
installerat är gråtonat.

![Dialogrutan Kryptera filer: programmet, en lösenfras eller mottagarnas nycklar, och två alternativ](shots/encryption.svg)

*Kryptera* arbetar på de markerade filerna, och allt inuti en markerad katalog. Varje fil skrivs bredvid sig själv
som `NAME.gpg` eller `NAME.age`.

- *Program* är *GnuPG (gpg)* eller *age*.
- *Kryptera till* en *Lösenfras*, inskriven två gånger, eller till *Mottagarnas nycklar*. Mottagare åtskiljs med
  blanksteg: nyckel-ID:n eller fingeravtryck för gpg, nycklar eller filer med nycklar för age. *Nycklar* väljer
  bland gpg:s nycklar.
- *ASCII-armor* skriver de krypterade filerna som text; gpg ger dem namnet `NAME.asc`.
- *Ta bort original* tar bort varje fil när dess krypterade kopia har skrivits.

*Dekryptera* arbetar på de markerade krypterade filerna, eller den under markören, och skriver tillbaka var och en
bredvid sig själv under sitt namn utan ändelsen. En lösenfras efterfrågas bara när en fil behöver en, och en gång
för alla.

## Konvertera text

*Fil > Kodning > Konvertera text* skriver om de markerade textfilerna, eller den under markören, i en annan kodning
eller med andra radslut. Varje fil ändras på plats.

![Dialogrutan Konvertera textfiler: kodningen som ska skrivas, hur andra filer ska läsas, och radsluten](shots/convert-text.svg)

- *Kodning* är den kodning filerna skrivs i.
- *Läs icke-UTF-8 som* är den kodning som antas för en fil som inte är UTF-8 och saknar byteordningsmarkering. Om
  ingen är vald lämnas en sådan fil orörd.
- *Radslut*: *Behåll varje rads*, *LF (Unix)*, *CRLF (DOS, Windows)* eller *CR (klassisk Mac)*.
- *Behåll filtider* ger varje omskriven fil den tid den hade.

En fil som ser binär ut, en vars text den valda kodningen inte kan skriva, och en mycket stor fil lämnas orörda, och
du får veta varför. En fil som skulle bli oförändrad skrivs inte.

## Öppna med

*Fil > Öppna med* öppnar filen under markören i ett av skrivbordets program, valt ur en lista över de program som
hanterar dess typ, det vanliga först.

- *Andra program* listar alla andra installerade program.
- *Sätt som standard* väljer det program som typen öppnas i från och med nu, och öppnar ingenting.
- *Kommando* frågar efter en egen kommandorad. `!.!` i den står för filen; utan det hamnar filens namn sist.
  Kommandot körs i konsolen, och varje tillägg har en egen historik över de kommandon som använts.

Det kräver skrivbordets `gio` eller KDE:s verktyg; se *Skrivbordsintegration* på sidan
[Kommunikation](settings.md#kommunikation) i inställningarna. En fil på en server hämtas först. Det som ett
program ändrar skickas inte tillbaka; det som ett *Kommando* ändrar skickas, när kommandot är klart.

`Enter` på en fil som ingen post i `extensions.ini` tar hand om öppnar den också i skrivbordets program, så länge
*Övriga filer till skrivbordet* är ikryssat på sidan [Filpaneler](settings.md#filpaneler).

## Skriv ut

`Ctrl+F9`, eller *Fil > Skriv ut*, skriver ut de markerade filerna efter att ha frågat. De skickas till systemets
skrivare genom `lp`, eller `lpr` där `lp` saknas, som skriver ut på `$PRINTER` eller standardskrivaren. Kataloger
hoppas över, och varje fil avmarkeras när den har skickats till skrivaren. Redigeraren skriver ut sin text med
`F8`.
