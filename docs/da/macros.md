# Makroer

Navigator har to slags makroer: taster, du optager og afspiller hvor som helst, og makroer skrevet i en fil til
editoren.

## Tastemakroer

En tastemakro er en optagelse af det, du taster. Der er ni, nummereret fra 1 til 9, og de bevares fra en session til
den næste.

| Tast | Hvad den gør |
|---|---|
| `Ctrl+J` `R` `1` til `9` | Start optagelse i den makro |
| `Ctrl+J` `R` og et vilkårligt ciffer, under optagelse | Stop optagelsen |
| `Ctrl+J` `1` til `9` | Afspil den makro |

Tryk tasterne efter hinanden: `Ctrl+J`, derefter `R`, derefter cifret. Mens en makro optages, vises `>MACRO<` ved
siden af uret.

Alt, hvad du taster, optages, og det samme gælder det, du indsætter, i ethvert vindue eller enhver dialogboks.
Optagelsen kan ikke startes eller stoppes, mens en dialogboks er åben, så åbn boksen, efter du er begyndt, og luk den,
før du stopper.

Mens et program kører i konsollen eller i et kommandovindue, går `Ctrl+J` til programmet.

## Editormakroer

En editormakro er en liste af editorkommandoer med et navn. `Ctrl+J` `0` i [editoren](editor.md) viser de makroer, der
hører til den fil, der redigeres, og afspiller den, du vælger.

Makroerne står i `macros.ini`, som *Valg > Konfiguration > Redigér makrofil* åbner. En sektion angiver de filer, dens
makroer gælder for, med masker adskilt af `;`. Sektionen `[*]` gælder for alle filer.

```ini
[*]
MACRO Date and time
  InsertDate
  PRINT ' '
  InsertTime
ENDMACRO

[*.c;*.h]
MACRO Block
  PRINT '{'^M'}'
  MoveUp
ENDMACRO
```

Hver linje i en makro er en af disse:

| Linje | Hvad den gør |
|---|---|
| `PRINT 'text', n` | Taster teksten `n` gange; `n` kan udelades |
| `GOTOXY x, y` | Flytter markøren til kolonne `x` i linje `y`, begge talt fra 0 |
| `GOTOX x`, `GOTOY y` | Flytter kun til kolonnen eller kun til linjen |
| `MARK n`, `GOTO n` | Sætter mærke `n`, fra 1 til 9, eller går til det |
| `Command, n` | Kører en editorkommando `n` gange |

I `PRINT` skrives tekst i enkelte anførselstegn, og `''` inde i dem er et anførselstegn. Uden for anførselstegnene er
`^M` et kontroltegn, her `Enter`, og `#13` er et tegn angivet ved sin kode.

En kommando skrives med DOS Navigators navn for den, såsom `WordLeft`, `MoveUp` eller `DelChar`, eller med dens navn
i `keybindings.ini`, såsom `word_left`. Et navn, der ikke kendes, springes over, og du får at vide hvilket.

En linje, der begynder med `;`, er en kommentar.
