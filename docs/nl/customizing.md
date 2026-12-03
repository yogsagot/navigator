# Toetsen en kleuren

## Toetsenbindingen

*Opties > Configuratie > Toetsenbindingen* verandert welke toets wat doet. De toetsen staan in secties, één voor
elke plaats waar ze werken: overal, de bestandsbeheerder, de editor, de viewer, dialoogvensters enzovoort.

![Het venster Toetsenbindingen: de secties links, de opdrachten van één sectie met hun toetsen, en de knoppen rechts](shots/key-bindings.svg)

Kies een opdracht en druk op de toets die u ervoor wilt.

*Opslaan* schrijft de hele set naar een bestand, en *Laden* leest er een. Navigator wordt geleverd met vier sets:
de eigen standaardset, en sets naar het voorbeeld van WordStar, DOS Navigator 1.51 en Emacs.

De bindingen worden bewaard in `keybindings.ini` in de configuratiemap. Toetsen die de cursor in lijsten en in
tekst verplaatsen, liggen vast.

## Kleuren

*Opties > Kleuren* verandert de kleuren van het gebruikte thema.

![Het venster Kleuren: de groep Bestandspaneel gekozen, de delen ervan, de voorgrond- en achtergrondkleur, de attributen en een voorbeeld van de tekst](shots/colors.svg)

- *Groep* en *Deel* kiezen wat er gekleurd wordt.
- *Voorgrond* en *Achtergrond* kiezen uit de zestien kleuren; de regels ernaast nemen elke kleur aan, als naam of
  als `#rrggbb`.
- De vijf vakjes stellen vet, gedimd, cursief, onderstreept en omgekeerd in. Een vakje met `?` laat het attribuut
  zoals het item het erft.

Het scherm volgt terwijl u dingen wijzigt. *OK* bewaart de wijzigingen voor dit thema; *Annuleren* zet alles terug.

*Palet bewaren* slaat de kleuren op als een eigen thema, dat `--theme` en *Palet laden* dan vinden. *Palet laden*
neemt de kleuren van een ander thema over.

Om een ander thema te gebruiken, start u Navigator met `--theme NAME`; `--list-themes` noemt ze.
