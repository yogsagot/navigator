# Makrá

Navigator pozná dva druhy makier: klávesy, ktoré nahráte a prehráte kdekoľvek, a makrá zapísané v súbore pre
editor.

## Klávesové makrá

Klávesové makro je záznam toho, čo píšete. Je ich deväť, číslovaných od 1 do 9, a uchovávajú sa z jednej relácie
do druhej.

| Kláves | Čo robí |
|---|---|
| `Ctrl+J` `R` `1` až `9` | Spustí nahrávanie do tohto makra |
| `Ctrl+J` `R` a ľubovoľná číslica počas nahrávania | Zastaví nahrávanie |
| `Ctrl+J` `1` až `9` | Prehrá toto makro |

Klávesy stláčajte jeden po druhom: `Ctrl+J`, potom `R`, potom číslicu. Počas nahrávania makra sa vedľa hodín
zobrazuje `>MACRO<`.

Nahráva sa všetko, čo napíšete, aj to, čo vložíte, v ktoromkoľvek okne či dialógovom okne. Nahrávanie sa nedá
spustiť ani zastaviť, kým je otvorené dialógové okno, preto okno otvorte až po spustení nahrávania a zatvorte ho
pred jeho zastavením.

Kým v konzole alebo v príkazovom okne beží program, `Ctrl+J` dostane tento program.

## Makrá editora

Makro editora je pomenovaný zoznam príkazov editora. `Ctrl+J` `0` v [editore](editor.md) zobrazí zoznam makier
pre upravovaný súbor a prehrá to, ktoré vyberiete.

Makrá sú v súbore `macros.ini`, ktorý otvára *Možnosti > Konfigurácia > Upraviť súbor makier*. Sekcia určuje súbory,
pre ktoré jej makrá platia, maskami oddelenými znakom `;`. Sekcia `[*]` platí pre každý súbor.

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

Každý riadok makra je jedného z týchto druhov:

| Riadok | Čo robí |
|---|---|
| `PRINT 'text', n` | Napíše text `n`-krát; `n` možno vynechať |
| `GOTOXY x, y` | Presunie kurzor do stĺpca `x` riadka `y`, obe čísla sa počítajú od 0 |
| `GOTOX x`, `GOTOY y` | Presunie len na stĺpec, alebo len na riadok |
| `MARK n`, `GOTO n` | Nastaví značku `n`, od 1 do 9, alebo na ňu prejde |
| `Command, n` | Vykoná príkaz editora `n`-krát |

V `PRINT` sa text píše v jednoduchých úvodzovkách a `''` vnútri nich je jedna úvodzovka. Mimo úvodzoviek je `^M`
riadiaci znak, tu `Enter`, a `#13` je znak zadaný svojím kódom.

Príkaz sa zapisuje názvom, ktorý mu dal DOS Navigator, napríklad `WordLeft`, `MoveUp` alebo `DelChar`, alebo jeho
názvom v `keybindings.ini`, napríklad `word_left`. Neznámy názov sa preskočí a program vám povie, ktorý to bol.

Riadok, ktorý začína znakom `;`, je komentár.
