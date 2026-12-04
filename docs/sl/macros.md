# Makri

Navigator pozna dve vrsti makrov: tipke, ki jih posnamete in predvajate kjer koli, in makre, zapisane v datoteki za
urejevalnik.

## Makri tipk

Makro tipk je posnetek tistega, kar tipkate. Makrov je devet, oštevilčenih od 1 do 9, in se ohranijo iz seje v sejo.

| Tipka | Kaj naredi |
|---|---|
| `Ctrl+J` `R` `1` do `9` | Začne snemati v ta makro |
| `Ctrl+J` `R` in poljubna števka med snemanjem | Ustavi snemanje |
| `Ctrl+J` `1` do `9` | Predvaja ta makro |

Tipke pritiskajte eno za drugo: `Ctrl+J`, nato `R`, nato števka. Medtem ko se makro snema, je ob uri prikazan napis
`>MACRO<`.

Posname se vse, kar vtipkate, in tudi tisto, kar prilepite, v katerem koli oknu ali pogovornem oknu. Snemanja ni
mogoče začeti ali ustaviti, dokler je odprto pogovorno okno, zato okno odprite po začetku snemanja in ga zaprite
pred koncem.

Medtem ko v konzoli ali ukaznem oknu teče program, `Ctrl+J` prejme program.

## Makri urejevalnika

Makro urejevalnika je poimenovan seznam ukazov urejevalnika. `Ctrl+J` `0` v [urejevalniku](editor.md) prikaže
makre za datoteko, ki jo urejate, in predvaja izbranega.

Makri so v datoteki `macros.ini`, ki jo odpre *Možnosti > Konfiguracija > Uredi datoteko makrov*. Razdelek navaja
datoteke, za katere so njegovi makri, z maskami, ločenimi s `;`. Razdelek `[*]` velja za vsako datoteko.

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

Vsaka vrstica makra je ena od teh:

| Vrstica | Kaj naredi |
|---|---|
| `PRINT 'text', n` | Natipka besedilo `n`-krat; `n` lahko izpustite |
| `GOTOXY x, y` | Premakne kazalec v stolpec `x` vrstice `y`, oboje šteto od 0 |
| `GOTOX x`, `GOTOY y` | Premakne samo v stolpec ali samo v vrstico |
| `MARK n`, `GOTO n` | Nastavi oznako `n`, od 1 do 9, ali skoči nanjo |
| `Command, n` | Izvede ukaz urejevalnika `n`-krat |

V `PRINT` je besedilo zapisano v enojnih narekovajih, `''` znotraj njih pa je en narekovaj. Zunaj narekovajev je `^M`
nadzorni znak, tu `Enter`, `#13` pa znak, podan z njegovo kodo.

Ukaz se zapiše z imenom, ki ga zanj uporablja DOS Navigator, na primer `WordLeft`, `MoveUp` ali `DelChar`, ali z imenom
iz `keybindings.ini`, na primer `word_left`. Neznano ime se preskoči, o tem pa ste obveščeni.

Vrstica, ki se začne s `;`, je komentar.
