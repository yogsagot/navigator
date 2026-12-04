# Arkiv

Navigator visar ett arkiv som en katalog: `Enter` på en zip- eller tar-fil går in i den, och filerna i den kan
visas och kopieras ut som alla andra. Den här sidan handlar om att öppna, skapa och packa upp arkiv.

## Öppna ett arkiv

![En zip-fil öppnad i en panel i den detaljerade vyn: dess kataloger och filer med storlek, packad storlek, förhållande och datum, samt packad storlek och förhållande för filen under markören](shots/open-archive.svg)

`Enter` eller `Ctrl+PgDn` på ett arkiv går in i det; `..` högst upp i det går ut igen. `Enter` känner igen ett
arkiv på namnet: `.zip`, `.tar.gz`, `.7z`, `.deb` och liknande. *Fil > Arkiv > Öppna arkiv*, eller `Ctrl+PgDn`,
öppnar filen under markören som ett arkiv oavsett namn, vilket är sättet att se in i ett statiskt bibliotek (`.a`)
eller en AppImage, som `Enter` skulle köra. Med *ENTER öppnar arkiv* avkryssat på sidan
[Filpaneler](settings.md#filpaneler) i inställningarna är det bara `Ctrl+PgDn` som gör det.

Inuti kopierar `F5` ut filer. Där formatet kan ändras tar `F8` bort filer, och filer kan också kopieras in. Den
detaljerade vyn visar varje fils packade storlek och hur mycket den packades.

| Format | Vad det kräver | Kan ändras |
|---|---|---|
| ZIP, TAR, och TAR packat med gzip, bzip2 eller xz | Ingenting | Ja |
| En enskild fil packad med gzip, bzip2, xz eller lzma | Ingenting | Bara den filen |
| TAR eller en enskild fil packad med zstd | Programmet `zstd`, före Python 3.14 | Ja; en enskild fil, bara den filen |
| 7Z | 7-Zip (`7z`, `7zz` eller `7za`) | Ja |
| RAR | `unrar`, eller 7-Zips `7z` eller `7zz` | Bara med RARLAB:s `rar` |
| Debian- och RPM-paket, CPIO, statiska bibliotek (`.a`) | Ingenting | Nej |
| SquashFS-avbilder och AppImages | `unsquashfs`, från squashfs-tools | Nej |

När ett program saknas säger `Enter` vilket som ska installeras i stället för att köra filen. Ett arkiv med
lösenord frågar efter det.

## Testa ett arkiv

*Fil > Arkiv > Testa arkiv*, inuti ett arkiv, läser igenom de markerade filerna och kontrollerar var och en, eller
hela arkivet när markören står på `..` och inget är markerat. En fil som inte klarar kontrollen namnges. *Bara
testa* i dialogrutan [Packa upp](#packa-upp-filer) gör samma sak utifrån.

## Skapa ett arkiv

`Shift+F1`, eller *Fil > Arkiv > Skapa arkiv*, packar markeringen i ett nytt arkiv.

![Dialogrutan Skapa arkiv: arkivets namn, dess typ, komprimeringen och tre alternativ](shots/create-archive.svg)

- *Arkivera till* är arkivets namn. Raden öppnas med den andra panelens katalog; ett namn utan katalog skapar
  arkivet i den aktuella. *Träd* väljer katalogen i ett träd. Om arkivet redan finns får du frågan om du vill lägga
  till i det eller ersätta det.
- *Arkivtyp* väljer formatet. Namnets ändelse följer typen, och att skriva en ändelse väljer typen. En typ som
  kräver ett program du inte har installerat är gråtonad, och raden ovanför knapparna säger vilket.
- *Komprimering* byter tid mot storlek, från *Ingen* till *Ultra*. Nivåer som ett format inte har är gråtonade; en
  vanlig TAR har inga.
- *Lösenord* krypterar arkivet. Det finns för ZIP och 7Z när 7-Zip är installerat, och för RAR. Du ombeds skriva
  det en gång till.

Alternativ:

- *Spara sökvägnamn* behåller varje fils kataloger i arkivet, inte bara dess namn.
- *Flytta filer* tar bort filerna när de har hamnat i arkivet.
- *Följ symlänkar* packar det som en länk pekar på, inte själva länken.

## Packa upp filer

![Dialogrutan Packa upp filer: vart filerna ska packas upp, Packa upp med sökvägar ikryssat, Bara testa, och knapparna OK, Avbryt, Träd och Hjälp](shots/extract.svg)

`Shift+F2` på ett arkiv, eller *Fil > Arkiv > Packa upp arkiv*, packar upp det i den katalog du anger. Inuti ett
arkiv packar *Packa upp till* upp markeringen.

- *Packa upp med sökvägar* skapar arkivets kataloger. Utan det hamnar varje fil direkt i målkatalogen.
- *Bara testa* kontrollerar arkivet efter fel och skriver ingenting.

*Träd* väljer målkatalogen i ett träd.
