# Vergelijken

## Mappen vergelijken

*Paneel > Mappen vergelijken* vergelijkt de bestanden van de twee panelen op naam.

![Het venster Mappen vergelijken: wat te vergelijken, en wat te doen met de bestanden die verschillen](shots/compare-directories.svg)

- *Grootte vergelijken*, *Tijd vergelijken*, *Kenmerken vergelijken* en *Inhoud vergelijken* kiezen waardoor twee
  bestanden met dezelfde naam als gelijk gelden. Alleen *Inhoud vergelijken* leest de bestanden, en duurt langer.
- *Selecteren* markeert in elk paneel de bestanden die in het andere geen tegenhanger hebben. Door de gemarkeerde
  bestanden naar de andere kant te kopiëren, wordt de andere map bijgewerkt.
- *Deselecteren* heft in plaats daarvan de markering van die bestanden op.
- *Venster, recursief* vergelijkt de mappen met alles erin, en opent het venster Synchroniseren.

## Synchroniseren

Het venster Synchroniseren toont elk bestand dat alleen aan één kant staat of verschilt, met de map van het linker
paneel links. Elke rij heeft een actie: naar rechts kopiëren, naar links kopiëren, verwijderen of overslaan. Het
venster stelt er een voor, en het menu *Synchroniseren* wijzigt haar voor de rij onder de cursor of voor alle rijen
tegelijk.

![Het venster Synchroniseren: drie bestanden die verschillen, elk met de richting waarin het zou worden gekopieerd, en de groottes en datums aan beide kanten](shots/synchronize.svg)

- *Synchroniseren*, `F5`, voert de acties uit, en vraagt het eerst.
- *Bestanden vergelijken*, `Enter` of `F3`, toont de twee bestanden van de rij naast elkaar.
- *Opnieuw vergelijken*, `Ctrl+R`, leest beide mappen opnieuw.
- *Alleen links tonen*, *Alleen rechts tonen*, *Verschillende tonen* en *Gelijke tonen* kiezen welke rijen worden
  getoond.
- *Boomweergave*, `Ctrl+T`, toont de rijen als een boom van mappen.
- *Opties* stelt in hoe bestanden worden vergeleken, en een [bestandsmasker](panels.md#bestandsmaskers) voor welke
  bestanden worden bekeken.

### Opties

*Opties* in het venster Synchroniseren stelt in wat wordt vergeleken en hoe. *OK* vergelijkt beide mappen opnieuw.

- *Masker* kiest de bestanden die worden bekeken; leeg vergelijkt alles. Patronen worden gescheiden door `;`. Een
  `-` voor een patroon laat de bijbehorende bestanden weg, en een `/` erachter noemt mappen: `*.py;-.git/`.
- *Tijden zijn gelijk* zegt hoe dicht twee tijden bij elkaar moeten liggen: *Exact, op de seconde*, *Binnen 2
  seconden (FAT)*, of *Binnen een minuut (FTP)*.
- *Of precies een uur verschil* neemt ook tijden die een uur uit elkaar liggen als gelijk, wat een overgang naar of
  van zomertijd met een FAT-schijf doet.
- *Asymmetrisch: rechts wordt kopie van links* stelt voor te verwijderen wat alleen de rechterkant heeft, en elk
  bestand dat verschilt naar rechts te kopiëren, welk ook nieuwer is.

## Bestanden vergelijken

*Bestand > Bestanden vergelijken* toont twee bestanden naast elkaar met hun verschillen gemarkeerd. Het neemt de twee
gemarkeerde bestanden van het actieve paneel. Is er niets gemarkeerd, dan neemt het het bestand onder de cursor en het
bestand met dezelfde naam in het andere paneel, of, als er geen met die naam is, het bestand onder de cursor van het
andere paneel.

![Twee versies van een bestand naast elkaar, met de gewijzigde en toegevoegde regels gemarkeerd](shots/compare-files.svg)
