# Werken als root

Als een stap op uw schijf wordt geweigerd omdat u de rechten mist, kan Navigator hem opnieuw doen als root. Het vraagt
om uw wachtwoord via `sudo`, of laat `pkexec` erom vragen. Het wachtwoord wordt niet bewaard, maar de roottoegang
blijft na de laatste stap een paar minuten open, en sluit als Navigator stopt.

## De vraag Als root

Als kopiëren, verplaatsen, wissen, hernoemen, een map of koppeling maken, kenmerken wijzigen, opslaan in de editor of
een bestand lezen wordt geweigerd, biedt de melding *Als root* aan: naast *Skippen* en *Annuleren* als er nog meer
bestanden te verwerken zijn, zoals bij kopiëren of wissen, en anders alleen naast *Annuleren*. Kies het, geef uw
wachtwoord, en de stap wordt opnieuw gedaan als root -- en zo ook elke latere stap van dezelfde bewerking, zonder
opnieuw te vragen.

Een map ingaan die u niet mag lezen, stelt dezelfde vraag. Beantwoordt u die, dan toont het paneel de map als root:
het pad wordt getoond als `root:///path`, en kopiëren, wissen, bekijken, bewerken en de rest werken daar zoals overal
elders. Opdrachten die als uzelf zouden draaien in plaats van als root, zoals *In paneel* en *Harde links tonen*,
zijn daar grijs. Omhoog gaan naar een map die u wel mag lezen, brengt het paneel terug naar de schijf.

## Roottoegang

*Hulpmiddelen > Roottoegang verkrijgen* vraagt één keer om het wachtwoord en houdt de roottoegang open: tot ze wordt
gesloten, opent een map die u niet mag lezen zonder vragen als root, en draait de [console](console.md) een
root-shell die het paneel volgt. Zolang ze open is, staat *ROOT* op de menubalk naast de klok, en op de toetsenbalk
als de menubalk verborgen is of de console wordt getoond.

*Hulpmiddelen > Roottoegang sluiten* -- hetzelfde menu-item, hernoemd zolang de roottoegang open is -- of een klik op
*ROOT* sluit haar: de panelen die als root bladerden, gaan terug naar de schijf, en de console gaat terug naar uw
eigen shell.

De roottoegang sluit ook vanzelf als ze een tijd niet is gebruikt, en altijd als Navigator stopt.

## Instellingen

Op de pagina [Systeem](settings.md#systeem) van de instellingen:

- *Roottoegang* kiest hoe u root wordt: *Auto* gebruikt `sudo`, anders `pkexec`; *sudo* en *pkexec* gebruiken dat
  programma; *Nooit aanbieden* zet het uit. Met *Nooit aanbieden*, of als geen van beide programma's is
  geïnstalleerd, biedt niets *Als root* aan.
- *Root open houden* is hoeveel minuten de roottoegang na de laatste stap open blijft. Met `0` sluit ze zodra elke
  bewerking eindigt.

Draait Navigator al als root, dan wordt niets aangeboden: elke stap is van root.
