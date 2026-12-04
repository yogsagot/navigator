# Makroer

Navigator har to slags makroer: taster du tar opp og spiller av hvor som helst, og makroer skrevet i en fil for
redigereren.

## Tastemakroer

En tastemakro er en opptak av det du taster. Det finnes ni, nummerert fra 1 til 9, og de beholdes fra en økt til den
neste.

| Tast | Hva den gjør |
|---|---|
| `Ctrl+J` `R` `1` til `9` | Start opptak til den makroen |
| `Ctrl+J` `R` og et vilkårlig siffer, under opptak | Stopp opptaket |
| `Ctrl+J` `1` til `9` | Spill av den makroen |

Trykk tastene etter hverandre: `Ctrl+J`, så `R`, så sifferet. Mens en makro tas opp, vises `>MACRO<` ved siden av
klokken.

Alt du taster tas opp, og det du limer inn, i et hvilket som helst vindu eller en hvilken som helst dialogboks. Opptak
kan ikke startes eller stoppes mens en dialogboks er åpen, så åpne boksen etter at du har startet, og lukk den før du
stopper.

Mens et program kjører i konsollet eller i et kommandovindu, går `Ctrl+J` til programmet.

## Redigeringsmakroer

En redigeringsmakro er en liste med redigeringskommandoer som har et navn. `Ctrl+J` `0` i [redigereren](editor.md)
viser makroene for filen som redigeres, og spiller av den du velger.

Makroene ligger i `macros.ini`, som *Alternativer > Konfigurasjon > Rediger makrofil* åpner. En seksjon navngir
filene makroene gjelder for, med masker atskilt med `;`. Seksjonen `[*]` gjelder for alle filer.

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

Hver linje i en makro er en av disse:

| Linje | Hva den gjør |
|---|---|
| `PRINT 'text', n` | Skriver teksten `n` ganger; `n` kan utelates |
| `GOTOXY x, y` | Flytter markøren til kolonne `x` på linje `y`, begge talt fra 0 |
| `GOTOX x`, `GOTOY y` | Flytter bare til kolonnen, eller bare til linjen |
| `MARK n`, `GOTO n` | Setter merke `n`, fra 1 til 9, eller går til det |
| `Command, n` | Kjører en redigeringskommando `n` ganger |

I `PRINT` skrives teksten i enkle anførselstegn, og `''` inni dem er ett anførselstegn. Utenfor anførselstegnene er
`^M` et kontrolltegn, her `Enter`, og `#13` er et tegn gitt ved koden sin.

En kommando skrives med DOS Navigators navn på den, som `WordLeft`, `MoveUp` eller `DelChar`, eller med navnet
den har i `keybindings.ini`, som `word_left`. Et navn som ikke er kjent, hoppes over, og du får beskjed om hvilket.

En linje som begynner med `;`, er en kommentar.
