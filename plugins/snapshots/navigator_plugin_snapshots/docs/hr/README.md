# Snimke

Dodatak za snimke prikazuje ranije inačice mape ili datoteke, iz snimki koje vaš datotečni sustav već čuva:

| Vrsta | Odakle dolaze |
|---|---|
| snapper | Btrfs snimke koje izrađuje snapper (openSUSE, Fedora i drugi), s njihovim datumima i opisima |
| Timeshift | Snimke Timeshifta, u načinu Btrfs i u načinu rsync (i na drugom disku) |
| ZFS | Snimke ZFS skupa podataka |
| `.snapshot` | Snimke koje NetApp ili drugi datotečni poslužitelj nudi putem NFS-a ili SMB-a |

Ništa se ne mijenja: snimke se samo čitaju, a vraćanje nečega obično je kopiranje.

## Prethodne inačice

`Disk > Dodaci > Prethodne inačice...` navodi snimke koje sadrže mapu aktivne ploče, najnovije prve, s datumom,
vrstom, nazivom i opisom. Snimka izrađena prije nego što je mapa postojala kaže *(tada nije postojao)*. Odaberite
jednu: aktivna ploča prelazi u mapu kakva je bila u toj snimci, a druga ploča u mapu kakva je sada. Da biste vratili
datoteku, kopirajte je na drugu stranu tipkom `F5`.

Kad je ploča već unutar snimke, popis počinje s *Trenutna inačica*, koja je vraća u mapu kakva je sada.

## Usporedi sa snimkom

`Disk > Dodaci > Usporedi sa snimkom...` traži snimku na isti način, postavlja ploče jednu uz drugu i otvara prozor
*Uskladi*: svaku datoteku koja se razlikuje između snimke i sadašnjeg stanja, kroz oba stabla. Njegova tipka `F5`
kopira odabranu stranu na drugu, kao u `Usporedi mape`.

## Inačice datoteke

*Inačice ove datoteke*, u izborniku desnog klika na datoteci (pod *Dodaci*), navodi kopiju te datoteke u svakoj
snimci koja je ima, najnovije prve. Njihove veličine i datumi pokazuju koje se razlikuju. `F3` prikazuje jednu, `F5`
je kopira natrag, a `..` vraća u mapu.

## Kad se ništa ne pronađe

- Mapa je na datotečnom sustavu bez snimki (ext4, XFS bez LVM snimki): nema se što prikazati.
- Snimke pripadaju korisniku root. Na openSUSE-u `/.snapshots` može čitati samo root, i dodatak to i kaže umjesto da
  ne pronađe ništa. Pokrenite Navigator kao root ili dopustite svojem korisniku da čita snimke kako biste ih vidjeli.
- ZFS snimke navode se po nazivu bez zavirivanja u njih, pa se snimka izrađena prije nego što je mapa postojala
  otkrije tek kad je otvorite.
