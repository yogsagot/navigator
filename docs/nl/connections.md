# Verbindingen

Hoe een paneel op een server wordt gezet, en hoe de verbindingen die u gebruikt worden bewaard. Wat elk soort plaats
is, en de andere manieren om er een te bereiken, staan in [Andere plaatsen dan de schijf](drives.md).

## De verbindingsbeheerder

Elk item van *Hulpmiddelen > Link*, zoals *SSH (SFTP)* (`Alt+F11`), opent links de bewaarde verbindingen voor dat
protocol en rechts de regels van één verbinding.

![Het venster SSH-verbinding: links drie opgeslagen verbindingen, rechts de naam, host, gebruiker, poort en map van de eerste](shots/link-manager.svg)

- Het venster opent met lege regels. Vul ze in en druk op *Verbinden* voor een verbinding die niet wordt bewaard.
- Kies een verbinding onder *Opgeslagen* om haar in de regels te zetten. Een dubbelklik verbindt ermee.
- *Nieuw* maakt een bewaarde verbinding, onder een naam die u kunt overschrijven. *Opslaan* bewaart wat u hebt
  gewijzigd; een gewijzigde verbinding wordt gemarkeerd met `*`, en als u haar verlaat, wordt gevraagd of u wilt
  opslaan. *Wissen* verwijdert de verbinding.
- *Verbinden* stuurt het actieve paneel daarheen. Vanuit *Hulpmiddelen > Externe shell* opent het in plaats daarvan
  een shell in een venster.

De regels zijn die van [een verbinding](#een-verbinding). Elke regel onthoudt wat ze eerder bevatte; `Down` op een
regel opent haar geschiedenis.

De SSH-beheerder heeft er nog drie:

- *ssh-opties* worden aan `ssh` doorgegeven als een externe shell wordt geopend.
- *Forwards* stelt de [port forwards](#port-forwards) van de verbinding in.
- *Sleutel kopiëren* zet een van uw publieke sleutels op de server, zodat latere verbindingen geen wachtwoord nodig
  hebben.

*Configureren* in de rclone-beheerder voert `rclone config` uit om remotes in te stellen.

## Een verbinding

![Het ingevulde venster SSH-verbinding: host, gebruiker, poort, map en naam, en Bewaren in de verbindingslijst](shots/connect.svg)

| Regel | Wat het is |
|---|---|
| *Host* | De naam of het adres van de server. Voor SSH werkt een `Host`-naam uit `~/.ssh/config`, en wat het bestand zegt, vult een lege gebruiker en poort in |
| *Gebruiker* | De gebruiker als wie wordt verbonden |
| *Port* | De poort, als het niet de gebruikelijke van het protocol is |
| *Map* | Waar het paneel op de server begint |
| *Naam* | De naam waaronder de verbinding wordt bewaard |

De regels verschillen een beetje per protocol: een FTP-verbinding heeft *Versleutelen met TLS*, wat er FTPS van
maakt, en een GVfs/KIO-plaats heeft alleen een *Naam* en een *URI*.

*Bewaren in de verbindingslijst* slaat de verbinding op onder haar naam, om in één stap opnieuw te verbinden.

## Wachtwoorden en wachtzinnen

Om het wachtwoord van een server, of de wachtzin van een privésleutel, wordt gevraagd als de verbinding er een nodig
heeft. *Opslaan in sleutelbos* onthoudt het in de sleutelbos van het bureaublad, zodat er niet opnieuw om wordt
gevraagd. Het wordt alleen getoond waar er een sleutelbos is om het in te bewaren.

## Een onbekende hostsleutel

De eerste keer dat u met een SSH-server verbindt, staat zijn hostsleutel niet in `~/.ssh/known_hosts`, en wordt u
gevraagd of u wilt doorgaan, zoals `ssh` dat vraagt.

![De vraag Onbekende SSH-host: de host, het type sleutel en de vingerafdruk, en de knoppen Accepteren, Opslaan en Annuleren](shots/host-key.svg)

- *Accepteren* vertrouwt de sleutel alleen voor deze verbinding.
- *Opslaan* schrijft hem ook naar `~/.ssh/known_hosts`, zodat u niet opnieuw wordt gevraagd.
- *Annuleren* maakt geen verbinding.

Vergelijk de getoonde vingerafdruk met een die u van de beheerder van de server hebt gekregen, voordat u accepteert.

## Port forwards

*Forwards* in de SSH-beheerder toont de port forwards van een verbinding. *Toevoegen*, *Bewerken* en *Wissen*
wijzigen de lijst, die met de verbinding wordt bewaard als u haar opslaat.

![Het venster Port forwards: twee lokale forwards, een externe en een dynamische SOCKS-forward, met Toevoegen, Bewerken en Wissen](shots/port-forwards.svg)

| Soort | Wat hij doet |
|---|---|
| *Lokaal (-L)* | Een poort op deze machine leidt naar het doel, bereikt vanaf de server |
| *Extern (-R)* | Een poort op de server leidt naar het doel, bereikt vanaf deze machine |
| *Dynamisch, SOCKS (-D)* | Een poort op deze machine is een SOCKS-proxy via de server |

*Luisteradres* en *Luisterpoort* zijn de kant die op verbindingen wacht, en *Doelhost* en *Doelpoort* waar ze heen
worden gestuurd. Een dynamische forward heeft geen doel.

## Opgeslagen verbindingen

*Hulpmiddelen > Opgeslagen links* toont de bewaarde verbindingen van elk protocol in één venster. *Verbinden* opent
die onder de cursor, *Bewerken* wijzigt haar, *Toevoegen* maakt een nieuwe en *Wissen* verwijdert haar. De
wijzigingen worden bewaard als u het venster verlaat met *OK*.

![Het venster Opgeslagen verbindingen: vijf verbindingen via SFTP, FTP, SMB en S3, elk met naam, protocol en server](shots/saved-links.svg)

*Hulpmiddelen > Verbinding verbreken*, `Alt+H`, sluit een verbinding; een paneel dat haar toonde, gaat terug naar de
schijf.
