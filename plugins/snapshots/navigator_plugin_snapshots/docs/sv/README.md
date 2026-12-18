# Ögonblicksbilder

Insticksprogrammet för ögonblicksbilder visar tidigare versioner av en katalog eller en fil, ur de ögonblicksbilder som ditt filsystem redan sparar:

| Typ | Var de kommer ifrån |
|---|---|
| snapper | Btrfs-ögonblicksbilder som snapper tar (openSUSE, Fedora med flera), med datum och beskrivningar |
| Timeshift | Timeshifts ögonblicksbilder, i Btrfs-läge och i rsync-läge (även på en annan disk) |
| ZFS | En ZFS-datamängds ögonblicksbilder |
| `.snapshot` | De ögonblicksbilder som en NetApp eller en annan filserver erbjuder över NFS eller SMB |

Ingenting ändras: ögonblicksbilderna läses bara, och att få tillbaka något är en vanlig kopiering.

## Tidigare versioner

`Disk > Insticksprogram > Tidigare versioner...` listar de ögonblicksbilder som innehåller den aktiva panelens katalog, nyaste först, med datum, typ, namn och beskrivning. En ögonblicksbild som togs innan katalogen fanns visar *(fanns inte då)*. Välj en: den aktiva panelen går till katalogen som den var i den ögonblicksbilden, och den andra panelen till katalogen som den är nu. För att återställa en fil kopierar du den över med `F5`.

När panelen redan är inne i en ögonblicksbild börjar listan med *Nuvarande version*, som tar den tillbaka till katalogen som den är nu.

## Jämför med ögonblicksbild

`Disk > Insticksprogram > Jämför med ögonblicksbild...` frågar efter en ögonblicksbild på samma sätt, ställer panelerna sida vid sida och öppnar fönstret *Synkronisera*: varje fil som skiljer sig mellan ögonblicksbilden och nu, ner genom båda träden. Dess `F5` kopierar den valda sidan över, som i `Jämför kataloger`.

## Versioner av en fil

*Versioner av den här filen*, i en fils högerklicksmeny (under *Insticksprogram*), listar filens kopia i varje ögonblicksbild som har en, nyaste först. Deras storlekar och datum visar vilka som skiljer sig. `F3` visar en, `F5` kopierar tillbaka den, och `..` återgår till katalogen.

## När inget hittas

- Katalogen ligger på ett filsystem utan ögonblicksbilder (ext4, XFS utan LVM-ögonblicksbilder): det finns inget att visa.
- Ögonblicksbilderna tillhör root. På openSUSE kan `/.snapshots` bara läsas av root, och insticksprogrammet säger det i stället för att inte hitta något. Kör Navigator som root, eller låt din användare läsa ögonblicksbilderna, för att se dem.
- ZFS-ögonblicksbilder listas efter namn utan att man tittar in i dem, så att en ögonblicksbild togs innan katalogen fanns märks först när du öppnar den.
