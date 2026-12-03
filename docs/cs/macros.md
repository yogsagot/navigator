# Makra

Navigator má dva druhy maker: klávesy, které nahrajete a přehrajete kdekoli, a makra pro editor zapsaná v souboru.

## Klávesová makra

Klávesové makro je záznam toho, co píšete. Je jich devět, očíslovaných 1 až 9, a uchovávají se z jedné relace do
další.

| Klávesa | Co dělá |
|---|---|
| `Ctrl+J` `R` `1` až `9` | Zahájí nahrávání do daného makra |
| `Ctrl+J` `R` a libovolná číslice během nahrávání | Ukončí nahrávání |
| `Ctrl+J` `1` až `9` | Přehraje dané makro |

Klávesy stiskněte jednu po druhé: `Ctrl+J`, potom `R`, potom číslici. Během nahrávání makra se vedle hodin zobrazuje
`>MACRO<`.

Nahrává se vše, co napíšete, i to, co vložíte, v jakémkoli okně nebo dialogovém okně. Nahrávání nelze zahájit ani
ukončit, když je otevřeno dialogové okno, proto okno otevřete až po zahájení a zavřete je před ukončením.

Když v konzoli nebo v příkazovém okně běží program, `Ctrl+J` jde tomuto programu.

## Makra editoru

Makro editoru je pojmenovaný seznam příkazů editoru. `Ctrl+J` `0` v [editoru](editor.md) vypíše makra pro
upravovaný soubor a přehraje to, které vyberete.

Makra jsou v souboru `macros.ini`, který otevře *Volby > Konfigurace > Soubor maker*. Oddíl uvádí soubory, pro které
jsou jeho makra určena, maskami oddělenými znakem `;`. Oddíl `[*]` platí pro všechny soubory.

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

Každý řádek makra je jedním z těchto:

| Řádek | Co dělá |
|---|---|
| `PRINT 'text', n` | Napíše text `n`krát; `n` lze vynechat |
| `GOTOXY x, y` | Přesune kurzor na sloupec `x` řádku `y`, obojí počítáno od 0 |
| `GOTOX x`, `GOTOY y` | Přesune se jen na sloupec, nebo jen na řádek |
| `MARK n`, `GOTO n` | Nastaví značku `n`, od 1 do 9, nebo na ni přejde |
| `Command, n` | Spustí příkaz editoru `n`krát |

V `PRINT` se text píše do jednoduchých uvozovek a `''` uvnitř nich znamená uvozovku. Mimo uvozovky je `^M` řídicí
znak, zde `Enter`, a `#13` je znak zadaný svým kódem.

Příkaz se zapisuje jménem, které mu dal DOS Navigator, například `WordLeft`, `MoveUp` nebo `DelChar`, nebo jeho
jménem v `keybindings.ini`, například `word_left`. Neznámé jméno se přeskočí a dozvíte se, které to bylo.

Řádek začínající znakem `;` je komentář.
