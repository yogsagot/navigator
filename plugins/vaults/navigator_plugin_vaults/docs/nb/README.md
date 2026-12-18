# Hvelv

Utvidelsen vaults åpner krypterte hvelv i et panel: du oppgir passordet, og panelet viser filene inni, dekryptert, slik
at du kan arbeide med dem som i en hvilken som helst mappe. Å låse hvelvet lukker det igjen.

| Type | Hva et hvelv er | Krever |
|---|---|---|
| gocryptfs | En mappe som inneholder `gocryptfs.conf` | `gocryptfs` og FUSE |
| CryFS | En mappe som inneholder `cryfs.config` | `cryfs` og FUSE |
| VeraCrypt | En volumfil, `.hc` (eller TrueCrypts `.tc`) | `veracrypt`, og tillatelse til å montere (den ber om det gjennom sudo) |

En type der programmet ikke er installert, sier hva som må installeres.

## Åpning

- `Enter` på et hvelvs `gocryptfs.conf` eller `cryfs.config`, eller på et VeraCrypt-volum.
- `Disk > Utvidelser > Krypterte hvelv > Åpne hvelv...`: hvelvet under markøren, eller hvelvmappen panelet står i.
- *Åpne hvelv...* i et hvelvs høyreklikkmeny (under *Utvidelser*).

Passordet spørres om i en dialogboks (på nytt hvis det var feil) og gis til verktøyet privat: det vises aldri på en
kommandolinje andre brukere kunne se. Hvelvet åpnes i en privat mappe som tilhører Navigator, og panelet går dit. Åpne
hvelv står i `Alt+F1`/`Alt+F2`-boksen.

## Låsing

`Disk > Utvidelser > Krypterte hvelv > Lås hvelv` låser hvelvet panelet står i (eller spør hvilket, når flere er åpne),
og *Lås alle* låser hvert eneste ett. Hvert panel inne i det går først tilbake til mappen der hvelvet ligger, så ingenting
holder det åpent; et hvelv som fortsatt er opptatt et øyeblikk, prøves igjen.

Når Navigator avsluttes, låses hvelvene det åpnet. Et hvelv som ble stående åpent etter en økt som ikke endte normalt,
ryddes opp ved neste oppstart.

## Innstillinger

I `navigator.ini`, under `[plugin_vaults]`:

| Innstilling | Hva den gjør |
|---|---|
| `enter_opens_vault` | `Enter` på et hvelvs konfigurasjonsfil eller volum åpner hvelvet (på i begynnelsen); av, åpner `Enter` den som en hvilken som helst fil |
| `lock_on_exit` | Lås de åpne hvelvene når Navigator avsluttes (på i begynnelsen) |
