# Makrokomandos

Navigator turi dviejų rūšių makrokomandas: klavišų įrašus, kuriuos galima įrašyti ir paleisti bet kur, ir faile
užrašytas makrokomandas redaktoriui.

## Klavišų makrokomandos

Klavišų makrokomanda yra to, ką renkate, įrašas. Jų yra devynios, sunumeruotos nuo 1 iki 9, ir jos išsaugomos tarp
seansų.

| Klavišas | Ką daro |
|---|---|
| `Ctrl+J` `R` `1` iki `9` | Pradeda įrašymą į tą makrokomandą |
| `Ctrl+J` `R` ir bet kuris skaitmuo, kol įrašoma | Baigia įrašymą |
| `Ctrl+J` `1` iki `9` | Paleidžia tą makrokomandą |

Klavišus spauskite vieną po kito: `Ctrl+J`, tada `R`, tada skaitmuo. Kol makrokomanda įrašoma, šalia laikrodžio
rodoma `>MACRO<`.

Įrašoma viskas, ką renkate, ir tai, ką įdedate, bet kuriame lange ar dialogo lange. Kol atvertas dialogo langas,
įrašymo pradėti ar baigti negalima, todėl langą atverkite pradėję įrašyti ir uždarykite prieš baigdami.

Kol konsolėje ar komandų lange veikia programa, `Ctrl+J` eina tai programai.

## Redaktoriaus makrokomandos

Redaktoriaus makrokomanda yra redaktoriaus komandų sąrašas su pavadinimu. `Ctrl+J` `0` [redaktoriuje](editor.md)
parodo redaguojamo failo makrokomandų sąrašą ir paleidžia pasirinktą.

Makrokomandos yra faile `macros.ini`, kurį atveria *Parinktys > Konfigūracija > Redaguoti makrokomandų failą*.
Skyrius nurodo failus, kuriems skirtos jo makrokomandos, kaukėmis, atskirtomis `;`. Skyrius `[*]` skirtas
kiekvienam failui.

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

Kiekviena makrokomandos eilutė yra viena iš šių:

| Eilutė | Ką daro |
|---|---|
| `PRINT 'text', n` | Surenka tekstą `n` kartų; `n` galima praleisti |
| `GOTOXY x, y` | Perkelia žymeklį į `x` stulpelį `y` eilutėje, abu skaičiuojami nuo 0 |
| `GOTOX x`, `GOTOY y` | Perkelia tik į stulpelį arba tik į eilutę |
| `MARK n`, `GOTO n` | Nustato žymę `n`, nuo 1 iki 9, arba pereina prie jos |
| `Command, n` | Vykdo redaktoriaus komandą `n` kartų |

`PRINT` tekstas rašomas viengubose kabutėse, o `''` jose reiškia kabutę. Už kabučių `^M` yra valdymo simbolis, čia
`Enter`, o `#13` -- simbolis, nurodytas jo kodu.

Komanda rašoma DOS Navigator jai duotu pavadinimu, pavyzdžiui, `WordLeft`, `MoveUp` ar `DelChar`, arba jos pavadinimu
faile `keybindings.ini`, pavyzdžiui, `word_left`. Nežinomas pavadinimas praleidžiamas ir jums pasakoma, koks.

Eilutė, prasidedanti `;`, yra komentaras.
