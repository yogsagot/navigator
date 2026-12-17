# Git

De git-plugin brengt git naar Navigator: de status van elk bestand en de branch in de panelen, en de git-hulpmiddelen
van PyCharm -- de geschiedenis van een repository met zijn branches, een venster om wijzigingen te stagen en te
committen, en het branchesvak. Hij werkt op de repository waarin het actieve paneel staat en voert het commando `git`
zelf uit, dus hij heeft alleen een geïnstalleerde git nodig.

| Commando | Toets | Wat het opent |
|---|---|---|
| `Hulpmiddelen > Plugins > Git > Log` | `Ctrl+Shift+G` | [De log](#de-log) |
| `Hulpmiddelen > Plugins > Git > Commit...` | `Alt+Shift+G` | [Het Commit-venster](#het-commit-venster) |
| `Hulpmiddelen > Plugins > Git > Branches...` | `Ctrl+Shift+B` | [Branches](#branches) |

Een toets die een andere plugin of uw eigen toetsenbindingen al gebruiken, blijft vrij;
`Opties > Configuratie > Toetsenbindingen` toont de toetsen van de vensters onder *Git-log* en *Git-commit*. Buiten
een repository zijn de commando's grijs en zegt het menu waarom. Het rechtsklikmenu van een bestand in een paneel
(onder *Plugins*) heeft *Git: geschiedenis van dit bestand*, dat de log van alleen dat bestand opent.

## De log

Links staan de branches: *Alle branches*, de uitgecheckte (*HEAD*), de lokale, de externe per remote, en de tags.
`Enter` op een ervan toont de geschiedenis ervan.

Rechts staan de commits, de nieuwste eerst, elk met de commitgrafiek, de branches en tags die erop staan, het
onderwerp, de auteur, de datum en de korte hash. Wat u typt gaat naar de regel *Filter* erboven, die de commits
overhoudt waarvan het onderwerp, de auteur of de hash elk getypt woord bevat. De log leest zoveel commits als
`Opties > Instellingen > Git` aangeeft (aanvankelijk 1000).

Onder de commits staan de commit onder de cursor (de hash, auteur, datum en het hele bericht) en de bestanden die hij
wijzigde. `Enter` of `F3` op een bestand toont het naast zijn versie van vóór de commit.

| Toets | Wat hij doet |
|---|---|
| `Tab`, `Shift+Tab` | Wisselen tussen de branches, de commits en de bestanden |
| `Enter` | Op een branch de geschiedenis ervan tonen; op een commit naar de bestanden ervan gaan; op een bestand de wijzigingen ervan tonen |
| `F3` | Het bestand onder de cursor naast zijn versie van vóór de commit |
| `Ctrl+A` | De geschiedenis van alle branches |
| `Ctrl+R` | De repository opnieuw lezen |
| `Esc` | Het venster sluiten |

## Het Commit-venster

De wijzigingen in de werkmap, onder *Conflicten*, *Gestaged*, *Wijzigingen* en *Niet gevolgd*, elk bestand met de
letter die de panelen het geven: `M` gewijzigd, `A` toegevoegd, `D` verwijderd, `R` hernoemd, `?` niet gevolgd, `U`
in conflict. Een bestand dat zowel in wat gestaged is als daarna gewijzigd is, staat er twee keer.

| Toets | Wat hij doet |
|---|---|
| `Space`, `Ins` | Het bestand onder de cursor stagen, of het unstagen als het gestaged is; op de kop van een groep de hele groep. Een bestand in conflict stagen markeert het als opgelost |
| `Gray +`, `Gray -` | Alle wijzigingen stagen, alles unstagen |
| `Enter`, `F3` | Het bestand naast zijn andere versie: een gestaged bestand naast dat van HEAD, de andere naast wat gestaged is |
| `F4` | Het bestand bewerken |
| `Ctrl+Enter` | Committen |
| `Ctrl+R` | De werkmap opnieuw lezen |

Schrijf het bericht in de regel *Bericht*, of het geheel in de editor van Navigator met *Bericht...*: sla het daar
op en het venster neemt het terug. Vink *Wijzig vorige* aan om de laatste commit te wijzigen in plaats van een nieuwe
te maken; een leeg bericht wordt dan gevuld met dat van de laatste commit. *Commit* is grijs tot er iets gestaged is
en er een bericht is. *Herstellen...* draait na een vraag de wijzigingen in het bestand onder de cursor terug (of in
een hele groep, op de kop ervan); bestanden die git niet volgt, blijven ongemoeid.

Het venster leest de werkmap opnieuw wanneer Navigator een bestand opslaat of klaar is met kopiëren, verplaatsen of
wissen.

Andere plugins kunnen manieren om het bericht te schrijven toevoegen aan het menu *Git* van het venster:
*Bericht voorstellen (Assistent)...* van de assistant-plugin schrijft er een op basis van wat gestaged is.

## Branches

Een vak met de branches: de uitgecheckte is de titel, dan *Nieuwe branch...*, *Tag of revisie uitchecken...*, de
lokale branches en de externe. Een branch kiezen opent wat ermee gedaan kan worden:

- *Uitchecken* schakelt ernaar over. Een externe branch wordt uitgecheckt als een nieuwe lokale branch die hem volgt.
- *Nieuwe branch hiervan...* maakt een branch die daar begint en checkt hem uit.
- *In huidige samenvoegen* voegt hem samen in de uitgecheckte branch. Stopt het samenvoegen op conflicten, dan meldt
  een vak dat: los ze op, stage de bestanden in het Commit-venster en commit.
- *Hernoemen...* hernoemt een lokale branch.
- *Wissen* verwijdert na een vraag een lokale branch. Een branch waarvan de commits op geen enkele andere branch
  staan, wordt pas na een tweede vraag verwijderd.

Weigert git (bijvoorbeeld bij wijzigingen in de werkmap die een checkout zou overschrijven), dan wordt zijn eigen
melding getoond. Na elke wijziging lezen de panelen en de geopende vensters van de plugin de repository opnieuw.

## Status in de panelen

In een git-werkmap eindigt elk bestand en elke map die een paneel toont op een letter, in de kleuren van de
*VCS*-items van `Opties > Kleuren`:

| Letter | Betekenis |
|---|---|
| `M` | Gewijzigd |
| `A` | Toegevoegd (gestaged) |
| `D` | Verwijderd |
| `R` | Hernoemd of gekopieerd |
| `?` | Niet gevolgd |
| `!` | Genegeerd |
| `U` | Niet samengevoegd: een conflict om op te lossen |

Een map krijgt de sterkste letter van wat eronder gewijzigd is (`U`, dan `M`, `D`, `R`, `A`, `?`); een genegeerd
bestand zegt niets over zijn map. De titel van het paneel noemt de branch, met hoever die voor- en achterloopt op zijn
upstream (`main ↑2↓1`; een losgekoppelde HEAD toont zijn commit), en de tooltip van de titel zegt hetzelfde in woorden.
De branch maakt plaats voordat het pad te kort zou worden ingekort om nog te lezen.

Git wordt na elke lijst gelezen, op de eigen thread van de plugin, zodat een trage `git status` een paneel nooit
ophoudt. Met *Panelen automatisch vernieuwen* aan (`Opties > Bestandsbeheer > Instellingen`) is een `git add` of
`git commit` buiten Navigator meteen te zien. Alleen de lokale schijf wordt gelezen, nooit een archief of een
*Zoeken:*-lijst.

## Instellingen

`Opties > Instellingen > Git`:

| Instelling | Wat hij doet |
|---|---|
| *Commits per keer gelezen* | Hoeveel commits de log leest |
| *Commitgrafiek tekenen* | De grafiek naast de onderwerpen |
| *De log openen op alle branches* | De log begint met de geschiedenis van alle branches, anders met de uitgecheckte branch |
| *Git-status* | De letter van elk bestand en de branch in de panelen ([Status in de panelen](#status-in-de-panelen)) |
