# Makrók

A Navigatorban kétféle makró van: a rögzített billentyűk, amelyek bárhol visszajátszhatók, és a fájlba írt makrók
a szerkesztő számára.

## Billentyűmakrók

A billentyűmakró annak felvétele, amit begépel. Kilenc van belőlük, 1-től 9-ig számozva, és megmaradnak egyik
munkamenetről a másikra.

| Billentyű | Mit csinál |
|---|---|
| `Ctrl+J` `R` `1`–`9` | A rögzítés elindítása az adott makróba |
| `Ctrl+J` `R` és bármely számjegy rögzítés közben | A rögzítés leállítása |
| `Ctrl+J` `1`–`9` | Az adott makró lejátszása |

A billentyűket egymás után nyomja meg: `Ctrl+J`, majd `R`, majd a számjegyet. Amíg egy makró rögzítése folyik, az
óra mellett a `>MACRO<` felirat látható.

Minden rögzítésre kerül, amit begépel, és amit beilleszt, bármely ablakban vagy párbeszédablakban. A rögzítés nem
indítható el és nem állítható le, amíg egy párbeszédablak nyitva van, ezért a párbeszédablakot az indítás után
nyissa meg, és a leállítás előtt zárja be.

Amíg egy program fut a konzolban vagy egy parancsablakban, a `Ctrl+J` a programhoz jut el.

## Szerkesztőmakrók

A szerkesztőmakró szerkesztőparancsok névvel ellátott listája. A [szerkesztőben](editor.md) a `Ctrl+J` `0`
felsorolja a szerkesztett fájlhoz tartozó makrókat, és lejátssza a kiválasztottat.

A makrók a `macros.ini` fájlban vannak, amelyet a *Beállítások > Konfiguráció > Makrófájl szerkesztése* nyit meg.
Egy szakasz megnevezi azokat a fájlokat, amelyekre a makrói vonatkoznak, `;` jellel elválasztott maszkokkal. A `[*]`
szakasz minden fájlra vonatkozik.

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

Egy makró minden sora a következők egyike:

| Sor | Mit csinál |
|---|---|
| `PRINT 'text', n` | Begépeli a szöveget `n`-szer; az `n` elhagyható |
| `GOTOXY x, y` | A kurzort az `y` sor `x` oszlopára viszi, mindkettőt 0-tól számolva |
| `GOTOX x`, `GOTOY y` | Csak az oszlopra, illetve csak a sorra lép |
| `MARK n`, `GOTO n` | Beállítja az `n` jelzőt (1-től 9-ig), illetve odaugrik |
| `Command, n` | Lefuttat egy szerkesztőparancsot `n`-szer |

A `PRINT` sorban a szöveg egyszeres idézőjelek közé kerül, és a köztük álló `''` egy idézőjelet jelent. Az
idézőjeleken kívül a `^M` egy vezérlőkarakter, itt az `Enter`, a `#13` pedig a kódjával megadott karakter.

Egy parancs a DOS Navigator-beli nevével írható, például `WordLeft`, `MoveUp` vagy `DelChar`, vagy a
`keybindings.ini`-beli nevével, például `word_left`. Az ismeretlen nevet a Navigator átugorja, és közli, melyik volt
az.

A `;` jellel kezdődő sor megjegyzés.
