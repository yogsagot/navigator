# Dialogbokser

En dialogboks holder tastaturet til du lukker den.

## Taster i en dialogboks

| Tast | Hva den gjør |
|---|---|
| `Tab`, `Shift+Tab` | Gå til neste eller forrige kontroll |
| `Alt` og en uthevet bokstav | Gå til kontrollen med den bokstaven |
| `Enter` | Trykk standardknappen, den som er merket med piler |
| `Esc` | Lukk boksen uten å gjøre noe |
| `Space` | Merk av en avmerkingsboks, eller velg en alternativknapp |
| `Down` på en linje med en `↓` ved siden av | Åpne linjens historikk |
| `F1` | Vis hjelpen for denne boksen |

I en historikkliste tar `Enter` en oppføring, og `Del` glemmer den.

## Å velge en fil

Flere kommandoer ber om en fil med den samme boksen: navnet på en linje, og under den filene og mappene på stedet
det ses på.

![Åpne fil-boksen: en linje for navnet, mappene til venstre og filene til høyre](shots/file-dialog.svg)

- *Navn* er filens navn. Du kan skrive en hel sti. Et navn med `*` eller `?`, eller navnet på en mappe, lister de
  filene i stedet for å velge én.
- *Filer* lister filene som passer. Skriver du bokstaver der, finner du et navn som begynner med dem.
- *Mapper* lister mappene; `Enter` på en går inn i den.
- Feltet nederst viser stien, og størrelsen og datoen til filen under markøren.
- *OK*, eller `Enter` på en fil, velger den.

`Left` og `Right` flytter mellom listene og knappene.
