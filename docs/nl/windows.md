# Vensters

Bestandsbeheerders, viewers, editors en hulpmiddelen openen elk in een eigen venster op het bureaublad. Het menu
*Venster* schikt ze.

## Werken met vensters

| Toets | Wat deze doet |
|---|---|
| `F9` | Naar het volgende venster gaan |
| `Shift+F9` | Naar het vorige venster gaan |
| `Alt+0` | De vensters tonen |
| `Alt+Z` | Het venster vergroten tot het hele bureaublad, en terug |
| `Ctrl+F5` | Het venster verplaatsen met de pijltjes, of de grootte veranderen met `Shift` en de pijltjes; `Enter` houdt het zo, `Esc` zet het terug |
| `Ctrl+F4` | Het venster sluiten |

*Venster > Naast elkaar* en *Trapsgewijs* schikken alle vensters tegelijk, en *Alles sluiten* sluit ze allemaal.
Met de muis sleept u een venster aan de bovenrand, verandert u de grootte aan de rechterbenedenhoek, en brengt u
een venster naar voren door erop te klikken.

Elk venster heeft een nummer, dat in de vensterlijst wordt getoond.

## Twee weergaven van één tekst

*Venster > Nieuwe weergave*, of *Editor > Bestand > Nieuwe weergave*, opent een tweede venster op de tekst van de
voorste editor. Beide tonen dezelfde tekst: wat u in het ene typt, verschijnt in het andere, en ze delen één
geschiedenis voor ongedaan maken en één opslag. Elk heeft een eigen cursor, schuifpositie en blok, zodat u op twee
plaatsen in een lang bestand tegelijk kunt werken.

## Bewerkingen op de achtergrond

Kopiëren, verplaatsen of wissen kan naar de achtergrond worden gestuurd met *Achtergrond* in het voortgangsvenster.
Een percentage op de menubalk toont dan hoe ver het is, en een `?` dat het op een antwoord wacht. *Venster >
Achtergrondbewerking*, of een klik op het percentage, haalt het voortgangsvenster weer op; als er meer dan één
bewerking loopt, worden ze eerst getoond, de oudste eerst, met de cursor op een bewerking die op een antwoord
wacht.

## Het bureaublad opslaan

*Opties > Bureaublad opslaan* bewaart de vensters die open zijn: elke bestandsbeheerder met de mappen, weergaven en
sortering van zijn panelen, elke editor op zijn bestand en plaats, elke viewer op zijn bestand en plaats, elke tabel
op haar record, het boomvenster, het venster Volumes, de rekenmachine, de kalender, en waar elk venster staat.
*Opties > Bureaublad laden* sluit de vensters die nu open zijn en zet de bewaarde terug; het actieve paneel blijft in
de map waarin het nu staat, tenzij *Map behouden* is aangevinkt op de pagina [Opstarten](settings.md#opstarten) van
de instellingen. Als daar *Bureaublad auto opslaan* is aangevinkt, wordt het bureaublad opgeslagen wanneer u
afsluit en bij de volgende start teruggezet; mappen die op de [opdrachtregel](command-line.md) zijn opgegeven, gaan
vóór de opgeslagen mappen.

## Vensterlijst

`Alt+0`, of *Venster > Lijst*, toont de open vensters, het voorste eerst.

![Het venster Vensterbeheer met vier vensters: een editor, een viewer, de rekenmachine en de bestandsbeheerder](shots/window-list.svg)

- *OK*, of `Enter`, gaat naar het venster onder de cursor.
- Een cijfer gaat direct naar het venster met dat nummer.
- *Sluiten* sluit het venster onder de cursor. De lijst blijft open, zodat u er meerdere kunt sluiten.
- *Annuleren* laat alles zoals het is.

## Opdrachtpalet

`Alt+Shift+P`, of *Opdrachtpalet* in het menu `≡`, toont elke opdracht die geldt waar u bent: de items van de
menu's, waaronder die van het actieve venster zelf, en de opdrachten die alleen met een toets worden uitgevoerd.
Elke opdracht wordt met haar toets getoond, en een opdracht die nu niet kan worden uitgevoerd, is grijs.

![Het opdrachtpalet met 'copy' ingetypt en de drie opdrachten die erbij passen](shots/command-palette.svg)

Typ een paar letters van een opdracht, in volgorde, om de lijst te verkleinen. `Enter` voert de opdracht onder de
cursor uit, en `Esc` sluit de lijst.
