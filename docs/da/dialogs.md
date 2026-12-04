# Dialogbokse

En dialogboks holder tastaturet, indtil du lukker den.

## Taster i en dialogboks

| Tast | Hvad den gør |
|---|---|
| `Tab`, `Shift+Tab` | Gå til det næste eller det forrige kontrolelement |
| `Alt` og et fremhævet bogstav | Gå til kontrolelementet med det bogstav |
| `Enter` | Tryk på standardknappen, den der er markeret med pile |
| `Esc` | Luk boksen uden at gøre noget |
| `Space` | Sæt kryds i et felt, eller vælg en radioknap |
| `Down` på en linje med en `↓` ved siden af | Åbn linjens historik |
| `F1` | Vis hjælpen til denne boks |

I en historikliste tager `Enter` en post, og `Del` glemmer den.

## Valg af en fil

Flere kommandoer beder om en fil med den samme boks: navnet på en linje og under den filerne og mapperne på det
sted, der ses på.

![Boksen Åbn fil: en linje til navnet, mapperne til venstre og filerne til højre](shots/file-dialog.svg)

- *Navn* er filens navn. Du kan skrive en hel sti. Et navn med `*` eller `?`, eller navnet på en mappe, viser de
  filer i stedet for at vælge en.
- *Filer* viser de filer, der passer. Når du skriver bogstaver dér, finder den et navn, der begynder med dem.
- *Mapper* viser mapperne; `Enter` på en går ind i den.
- Ruden nederst viser stien samt størrelsen og datoen på filen under markøren.
- *OK*, eller `Enter` på en fil, vælger den.

`Left` og `Right` flytter mellem listerne og knapperne.
