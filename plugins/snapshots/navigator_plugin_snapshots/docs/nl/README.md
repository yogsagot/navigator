# Snapshots

De snapshots-plugin toont eerdere versies van een map of een bestand, uit de snapshots die uw bestandssysteem al
bewaart:

| Soort | Waar ze vandaan komen |
|---|---|
| snapper | Btrfs-snapshots gemaakt door snapper (openSUSE, Fedora en andere), met hun datum en beschrijving |
| Timeshift | De snapshots van Timeshift, in Btrfs-modus en in rsync-modus (ook op een andere schijf) |
| ZFS | De snapshots van een ZFS-dataset |
| `.snapshot` | De snapshots die een NetApp of een andere bestandsserver aanbiedt via NFS of SMB |

Er wordt niets gewijzigd: de snapshots worden alleen gelezen, en iets terughalen is een gewone kopie.

## Vorige versies

`Schijf > Plugins > Vorige versies...` toont de snapshots die de map van het actieve paneel bevatten, nieuwste eerst,
met datum, soort, naam en beschrijving. Een snapshot die is gemaakt voordat de map bestond, zegt *(toen niet aanwezig)*.
Kies er een: het actieve paneel gaat naar de map zoals die in die snapshot was, en het andere paneel naar de map zoals
die nu is. Om een bestand terug te zetten, kopieert u het naar de overkant met `F5`.

Staat het paneel al in een snapshot, dan begint de lijst met *Huidige versie*, die het terugbrengt naar de map zoals
die nu is.

## Vergelijken met snapshot

`Schijf > Plugins > Vergelijken met snapshot...` vraagt op dezelfde manier om een snapshot, zet de panelen naast
elkaar en opent het venster *Synchroniseren*: elk bestand dat verschilt tussen de snapshot en nu, door beide bomen
heen. `F5` daarin kopieert de gekozen kant naar de overkant, zoals in `Mappen vergelijken`.

## Versies van een bestand

*Versies van dit bestand*, in het rechtsklikmenu van een bestand (onder *Plugins*), toont de kopie van dat bestand in
elke snapshot die er een heeft, nieuwste eerst. Hun grootte en datum laten zien welke verschillen. `F3` bekijkt er
een, `F5` kopieert hem terug, en `..` keert terug naar de map.

## Als er niets gevonden wordt

- De map staat op een bestandssysteem zonder snapshots (ext4, XFS zonder LVM-snapshots): er is niets te tonen.
- De snapshots zijn van root. Op openSUSE kan `/.snapshots` alleen door root worden gelezen, en de plugin zegt dat in
  plaats van niets te vinden. Start Navigator als root, of geef uw gebruiker leesrecht op de snapshots, om ze te zien.
- ZFS-snapshots worden op naam getoond zonder dat erin wordt gekeken, dus een snapshot die is gemaakt voordat de map
  bestond, wordt pas ontdekt als u hem opent.
