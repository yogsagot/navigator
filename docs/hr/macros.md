# Makronaredbe

Navigator ima dvije vrste makronaredbi: tipke koje snimite i reproducirate bilo gdje te makronaredbe zapisane u
datoteci za uređivač.

## Makronaredbe tipki

Makronaredba tipki je snimka onoga što tipkate. Ima ih devet, označenih brojevima od 1 do 9, i čuvaju se od jedne
sesije do druge.

| Tipka | Što radi |
|---|---|
| `Ctrl+J` `R` `1` do `9` | Počinje snimanje u tu makronaredbu |
| `Ctrl+J` `R` i bilo koja znamenka, tijekom snimanja | Zaustavlja snimanje |
| `Ctrl+J` `1` do `9` | Reproducira tu makronaredbu |

Tipke pritišćite jednu za drugom: `Ctrl+J`, zatim `R`, zatim znamenku. Dok se makronaredba snima, pokraj sata se
prikazuje `>MACRO<`.

Snima se sve što utipkate, kao i ono što zalijepite, u bilo kojem prozoru ili dijaloškom okviru. Snimanje se ne
može započeti ni zaustaviti dok je otvoren dijaloški okvir, pa okvir otvorite nakon početka snimanja, a zatvorite
prije njegova završetka.

Dok se u konzoli ili u prozoru naredbi izvodi program, `Ctrl+J` odlazi tom programu.

## Makronaredbe uređivača

Makronaredba uređivača je popis naredbi uređivača s imenom. `Ctrl+J` `0` u [uređivaču](editor.md) navodi
makronaredbe za datoteku koju uređujete i reproducira onu koju odaberete.

Makronaredbe su u datoteci `macros.ini`, koju otvara *Mogućnosti > Konfiguracija > Uredi datoteku makronaredbi*.
Odjeljak navodi datoteke za koje su njegove makronaredbe, maskama odvojenima znakom `;`. Odjeljak `[*]` vrijedi za
sve datoteke.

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

Svaki redak makronaredbe je jedan od ovih:

| Redak | Što radi |
|---|---|
| `PRINT 'text', n` | Upisuje tekst `n` puta; `n` se može izostaviti |
| `GOTOXY x, y` | Premješta pokazivač u stupac `x` retka `y`, oboje brojeno od 0 |
| `GOTOX x`, `GOTOY y` | Premješta samo na stupac ili samo na redak |
| `MARK n`, `GOTO n` | Postavlja oznaku `n`, od 1 do 9, ili odlazi na nju |
| `Command, n` | Izvodi naredbu uređivača `n` puta |

U naredbi `PRINT` tekst se piše u jednostrukim navodnicima, a `''` unutar njih je navodnik. Izvan navodnika `^M`
je kontrolni znak, ovdje `Enter`, a `#13` je znak zadan svojim kodom.

Naredba se piše DOS Navigatorovim imenom za nju, kao što su `WordLeft`, `MoveUp` ili `DelChar`, ili imenom iz
`keybindings.ini`, kao što je `word_left`. Nepoznato ime se preskače, a vi dobivate poruku o tome koje je.

Redak koji počinje znakom `;` je komentar.
