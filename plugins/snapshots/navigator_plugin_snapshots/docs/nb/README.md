# Øyeblikksbilder

Utvidelsen for øyeblikksbilder viser tidligere versjoner av en mappe eller en fil, fra øyeblikksbildene filsystemet
ditt allerede tar vare på:

| Type | Hvor de kommer fra |
|---|---|
| snapper | Btrfs-øyeblikksbilder laget av snapper (openSUSE, Fedora og andre), med dato og beskrivelse |
| Timeshift | Timeshifts øyeblikksbilder, i Btrfs-modus og i rsync-modus (også på en annen disk) |
| ZFS | Øyeblikksbildene til et ZFS-datasett |
| `.snapshot` | Øyeblikksbildene en NetApp eller en annen filtjener tilbyr over NFS eller SMB |

Ingenting endres: øyeblikksbildene blir bare lest, og å hente noe tilbake er en vanlig kopiering.

## Tidligere versjoner

`Disk > Utvidelser > Tidligere versjoner...` viser øyeblikksbildene som inneholder mappen i det aktive panelet, nyeste
først, med dato, type, navn og beskrivelse. Et øyeblikksbilde tatt før mappen fantes, sier *(fantes ikke da)*. Velg
ett: det aktive panelet går til mappen slik den var i det øyeblikksbildet, og det andre panelet til mappen slik den er
nå. For å gjenopprette en fil kopierer du den over med `F5`.

Når panelet allerede er inne i et øyeblikksbilde, begynner listen med *Gjeldende versjon*, som tar det tilbake til
mappen slik den er nå.

## Sammenlign med øyeblikksbilde

`Disk > Utvidelser > Sammenlign med øyeblikksbilde...` spør etter et øyeblikksbilde på samme måte, setter panelene side
om side og åpner vinduet *Synkroniser*: hver fil som er forskjellig mellom øyeblikksbildet og nå, nedover begge trærne.
`F5` der kopierer den valgte siden over, som i `Sammenlign mapper`.

## Versjoner av en fil

*Versjoner av denne filen*, i en fils høyreklikkmeny (under *Utvidelser*), viser filens kopi i hvert øyeblikksbilde
som har en, nyeste først. Størrelser og datoer viser hvilke som er forskjellige. `F3` viser en, `F5` kopierer den
tilbake, og `..` går tilbake til mappen.

## Når ingenting blir funnet

- Mappen ligger på et filsystem uten øyeblikksbilder (ext4, XFS uten LVM-øyeblikksbilder): det er ingenting å vise.
- Øyeblikksbildene tilhører root. På openSUSE kan `/.snapshots` bare leses av root, og utvidelsen sier det i stedet
  for å finne ingenting. Kjør Navigator som root, eller la brukeren din lese øyeblikksbildene, for å se dem.
- ZFS-øyeblikksbilder vises etter navn uten at de blir sett inn i, så et øyeblikksbilde tatt før mappen fantes,
  oppdages først når du åpner det.
