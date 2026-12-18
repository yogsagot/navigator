# Pakketten

De plugin packages vertelt u uit welk geïnstalleerd pakket een bestand komt, en laat u bladeren door wat elk pakket
heeft geïnstalleerd. Hij leest de eigen pakketdatabase van het systeem: die van dpkg op Debian en Ubuntu, van pacman
op Arch, van rpm op Fedora en openSUSE.

## De kolom Pakket

Het venster *Kolommen instellen* (`Alt+K`) heeft voor de gedetailleerde weergave een kolom *Pakket*, aanvankelijk uit:
het pakket dat elk bestand heeft geïnstalleerd. Bestanden die door geen pakket zijn geïnstalleerd, en mappen die
meerdere pakketten delen, tonen niets. `Alt+B` (sorteervolgorde) heeft *op pakket*.

De eerste keer dat de kolom getoond wordt, wordt de pakketdatabase op de achtergrond gelezen, wat op een systeem met
veel pakketten een paar seconden duurt; de kolom vult zich wanneer dat klaar is. Hij wordt pas opnieuw gelezen nadat
er pakketten zijn geïnstalleerd of verwijderd.

## Pakket van dit bestand

*Pakket van dit bestand* in het rechtsklikmenu van een bestand (onder *Plugins*) zegt welk pakket het heeft
geïnstalleerd, met de versie, en biedt aan alle bestanden van dat pakket als zoeklijst te tonen, om ze te bekijken of
te kopiëren; `..` gaat terug naar de map.

Op een systeem waar `/bin` een link naar `/usr/bin` is, wordt een bestand gevonden welk van de twee paden het pakket
ook vermeldde.

## Geïnstalleerde pakketten

`Hulpmiddelen > Link > Geïnstalleerde pakketten...`, of het adres `pkg:///`, opent een paneel met elk geïnstalleerd
pakket, met zijn geïnstalleerde grootte. In een pakket staan de bestanden die het heeft geïnstalleerd, in hun mappen,
zoals ze nu op de schijf staan: `F3` bekijkt er een en `F5` kopieert het naar buiten. Daar kan niets worden gewijzigd.

In dat paneel brengt *Naar bestand op schijf* in het rechtsklikmenu (onder *Plugins*) het paneel naar het bestand waar
het werkelijk staat.
