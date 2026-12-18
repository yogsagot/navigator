# Hetktõmmised

Hetktõmmiste plugin näitab kataloogi või faili varasemaid versioone nendest hetktõmmistest, mida teie failisüsteem juba hoiab:

| Liik | Kust need pärinevad |
|---|---|
| snapper | snapperi tehtud Btrfs-i hetktõmmised (openSUSE, Fedora ja teised) koos kuupäevade ja kirjeldustega |
| Timeshift | Timeshifti hetktõmmised, Btrfs-režiimis ja rsync-režiimis (ka teisel kettal) |
| ZFS | ZFS-i andmekogumi (dataset) hetktõmmised |
| `.snapshot` | Hetktõmmised, mida NetApp või mõni muu failiserver pakub üle NFS-i või SMB |

Midagi ei muudeta: hetktõmmiseid ainult loetakse ja millegi tagasisaamine on tavaline kopeerimine.

## Varasemad versioonid

`Ketas > Pluginad > Varasemad versioonid...` loetleb hetktõmmised, mis sisaldavad aktiivse paneeli kataloogi, uusimad eespool, koos kuupäeva, liigi, nime ja kirjeldusega. Hetktõmmise juures, mis tehti enne kataloogi tekkimist, on kirjas *(siis polnud)*. Valige üks: aktiivne paneel läheb kataloogi sellisena, nagu see oli selles hetktõmmises, ja teine paneel kataloogi sellisena, nagu see on praegu. Faili taastamiseks kopeerige see klahviga `F5` teisele poole.

Kui paneel on juba hetktõmmise sees, algab loend kirjega *Praegune versioon*, mis viib paneeli tagasi kataloogi praegusesse olekusse.

## Võrdle hetktõmmisega

`Ketas > Pluginad > Võrdle hetktõmmisega...` küsib hetktõmmist samamoodi, paneb paneelid kõrvuti ja avab akna *Sünkroonimine*: kõik failid, mis hetktõmmise ja praeguse oleku vahel erinevad, mõlema puu kogu sügavuses. Selle akna `F5` kopeerib valitud poole teisele poole, nagu funktsioonis `Kataloogide võrdlus`.

## Faili versioonid

*Selle faili versioonid* faili paremklõpsumenüüs (all *Pluginad*) loetleb selle faili koopia igas hetktõmmises, kus see olemas on, uusimad eespool. Nende suurused ja kuupäevad näitavad, millised erinevad. `F3` näitab üht, `F5` kopeerib selle tagasi ja `..` viib tagasi kataloogi.

## Kui midagi ei leita

- Kataloog asub failisüsteemis, millel pole hetktõmmiseid (ext4, XFS ilma LVM-i hetktõmmisteta): pole midagi näidata.
- Hetktõmmised kuuluvad root'ile. openSUSE-s saab `/.snapshots` lugeda ainult root ja plugin ütleb seda, selle asemel et mitte midagi leida. Nende nägemiseks käivitage Navigator root'ina või lubage oma kasutajal hetktõmmiseid lugeda.
- ZFS-i hetktõmmised loetletakse nime järgi ilma neisse sisse vaatamata, nii et enne kataloogi tekkimist tehtud hetktõmmis selgub alles siis, kui selle avate.
