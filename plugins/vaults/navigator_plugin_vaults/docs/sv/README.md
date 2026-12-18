# Valv

Insticksprogrammet för valv öppnar krypterade valv i en panel: du anger lösenordet, och panelen visar filerna i
valvet, dekrypterade, så att du kan arbeta med dem som i vilken katalog som helst. Att låsa valvet stänger det igen.

| Typ | Vad ett valv är | Kräver |
|---|---|---|
| gocryptfs | En katalog som innehåller `gocryptfs.conf` | `gocryptfs` och FUSE |
| CryFS | En katalog som innehåller `cryfs.config` | `cryfs` och FUSE |
| VeraCrypt | En volymfil, `.hc` (eller TrueCrypts `.tc`) | `veracrypt`, och behörighet att montera (den ber om det via sudo) |

En typ vars program inte är installerat talar om vad som ska installeras.

## Öppna

- `Enter` på ett valvs `gocryptfs.conf` eller `cryfs.config`, eller på en VeraCrypt-volym.
- `Disk > Insticksprogram > Krypterade valv > Öppna valv...`: valvet under markören, eller den valvkatalog panelen står i.
- *Öppna valv...* i ett valvs högerklicksmeny (under *Insticksprogram*).

Lösenordet efterfrågas i en ruta (igen, om det var fel) och lämnas privat till verktyget: det syns aldrig på en
kommandorad som andra användare kunde se. Valvet öppnas i en privat katalog som tillhör Navigator, och panelen går
dit. Öppna valv listas i `Alt+F1`/`Alt+F2`-rutan.

## Låsa

`Disk > Insticksprogram > Krypterade valv > Lås valv` låser valvet panelen står i (eller frågar vilket, när flera är öppna), och
*Lås alla* låser vartenda ett. Varje panel som står i det går först tillbaka till katalogen där valvet ligger, så att
ingenting håller det öppet; ett valv som fortfarande är upptaget en kort stund försöks igen.

När Navigator avslutas låses de valv det öppnade. Ett valv som lämnats öppet av en session som inte avslutades
normalt städas upp vid nästa start.

## Inställningar

I `navigator.ini`, under `[plugin_vaults]`:

| Inställning | Vad den gör |
|---|---|
| `enter_opens_vault` | `Enter` på ett valvs konfigurationsfil eller volym öppnar valvet (på från början); av öppnar `Enter` den som vilken fil som helst |
| `lock_on_exit` | Lås de öppna valven när Navigator avslutas (på från början) |
