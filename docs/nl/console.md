# De opdrachtregel en de console

Onder de panelen staat een opdrachtregel, en achter de vensters staat een console: een terminal waarin uw shell
draait.

## De opdrachtregel

Alles wat u typt terwijl een paneel het toetsenbord heeft, gaat naar de opdrachtregel. `Enter` voert het uit in de
shell, in de map van het actieve paneel, en de uitvoer verschijnt in de console.

![De opdrachtregel met 'cat s' getypt en de lijst van de twee namen die het aanvullen](shots/completion.svg)

| Toets | Wat hij doet |
|---|---|
| `Enter` | De opdracht uitvoeren |
| `Ctrl+Enter` | De naam van het bestand onder de cursor op de regel zetten |
| `Ctrl+E`, `Ctrl+X` | De vorige en de volgende opdracht terughalen |
| `Tab` | Het woord dat getypt wordt aanvullen, als de regel tekst bevat |
| `Esc` | De regel wissen |

Zolang de regel tekst bevat, bewerken `Left`, `Right`, `Home` en `End` die. `Enter` op een programma in een paneel
voert het uit.

Na een opdracht lezen de panelen hun mappen opnieuw in, en het actieve paneel volgt de shell als de opdracht van
map is gewisseld.

## De console

`Ctrl+O` verbergt de vensters en toont de console; `Ctrl+O` nogmaals brengt ze terug. Zolang de vensters verborgen
zijn, gaan de toetsen naar de shell, of naar het programma dat erin draait.

![De console: twee opdrachten getypt achter de prompt van de shell, ls -l en git status --short, met hun uitvoer, en onderaan de opdrachtregel](shots/console.svg)

`Shift+PgUp` en `Shift+PgDn` schuiven terug door wat de console heeft getoond, en `Shift+Up` en `Shift+Down`
schuiven per regel.

Zolang er een programma in de console draait, krijgt het elke toets, ook `F1` en `F10`; verlaat eerst het
programma op zijn eigen manier.

## Een opdracht in een venster

Een opdracht kan in een eigen venster draaien, naast de panelen, in plaats van in de console. Begin de
opdrachtregel met `&`, of druk op `Shift+Enter` in plaats van `Enter`.

![Een externe shell in een venster met de titel ssh backup@files.example.org: de begroeting van de server en een df-opdracht met de uitvoer ervan](shots/command-window.svg)

Het programma in het venster krijgt elke toets behalve die welke een ander venster naar voren halen. Als het
eindigt, houdt het venster de uitvoer vast en zegt de titel hoe het is geëindigd; `Esc` of `Enter` sluit het. Wie
het venster sluit terwijl het programma draait, beëindigt het programma.

*Hulpmiddelen > Externe shell* opent in zo'n venster een shell op een server, in een container of op een apparaat.

## Een opdracht uitvoeren

*Bestand > Systeemopdracht uitvoeren* vraagt om een opdracht op een regel die zijn geschiedenis deelt met de
opdrachtregel.

- *In een venster* voert de opdracht uit in een eigen venster, niet in de console.
- *Gezoomd* opent dat venster over het hele bureaublad.
- *Modal* houdt het toetsenbord in dat venster tot het gesloten wordt.

## Opdrachtgeschiedenis

`Alt+F8`, of *Hulpmiddelen > Opdrachtgeschiedenis*, somt de opdrachten op die u hebt getypt, de nieuwste als
laatste.

![Het venster Opdrachtgeschiedenis: zes opdrachten, de eerste gemarkeerd als bewaard, en de knoppen Uitvoeren, Invoegen, Bewerken, Weghalen en Annuleren](shots/command-history.svg)

- *Uitvoeren*, of `Enter`, voert de opdracht onder de cursor uit.
- *Invoegen* zet hem op de opdrachtregel zonder hem uit te voeren.
- *Bewerken* wijzigt hem in een venster; de gewijzigde opdracht wordt de nieuwste.
- *Weghalen*, of `Del`, verwijdert hem uit de geschiedenis.

Typen op de lijst gaat naar de regel *Filter* erboven, en de lijst toont dan alleen de opdrachten die de tekst bevatten, ongeacht hoofd- of kleine letters; `Esc` wist die, en de *X* ernaast ook.

*Hulpmiddelen > Vage zoekopdracht in geschiedenis*, `Alt+Shift+F8`, doorzoekt met `fzf` de opdrachten die hier en
in de shell zijn getypt.

## Bestandsgeschiedenis

`Alt+PgDn` somt de eerder bekeken bestanden op en `Alt+PgUp` de eerder bewerkte bestanden; in het menu
*Hulpmiddelen* heten ze *Bekijkgeschiedenis* en *Bewerkgeschiedenis*. *Openen* opent het bestand onder de cursor
opnieuw, en *Item verwijderen* haalt het uit de lijst.
