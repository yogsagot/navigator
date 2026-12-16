# Makro

Navigator ir divejis škiras makro: tausteni, kurus īrakstot i atskaņojat jebkur, i makro, kuri redaktoram uzraksteiti
failā.

## Taustenu makro

Taustenu makro ir tuo, kū rakstot, īraksts. Jūs ir deviņi, numaruoti nu 1 da 9, i jī saglobuojas nu vīnys sesijis
da ūtrys.

| Tausteņs | Kū tys dora |
|---|---|
| `Ctrl+J` `R` `1` da `9` | Suok īrakstu itymā makro |
| `Ctrl+J` `R` i jebkura cyfra īrakstūt | Aptur īrakstu |
| `Ctrl+J` `1` da `9` | Atskaņoj itū makro |

Spīdit taustenus vīnu piec ūtra: `Ctrl+J`, tod `R`, tod cyfru. Kamār makro teik īraksteits, pi pulksteņa ir radzams
`>MACRO<`.

Teik īraksteits vyss, kū rakstot, i tys, kū īlimējot, jebkurā lūgā voi dialoga lūgā. Īrakstu navar suokt voi apturēt,
kamār ir attaiseits dialoga lūgs, tūlab attaiseit lūgu piec suokšonys i aiztaiseit jū pyrma apturēšonys.

Kamār konsolē voi komandu lūgā dorbojās programa, `Ctrl+J` aiziet iz programu.

## Redaktora makro

Redaktora makro ir redaktora komandu saroksts ar vuordu. `Ctrl+J` `0` [redaktorā](editor.md) paruoda makro, kuri
paradzāti lobojamajam failam, i atskaņoj tū, kuru izalaseit.

Makro ir failā `macros.ini`, kuru attaisa *Īstatejumi > Konfiguraceja > Makro fails*. Sadaļa nūsauc failus, kam
paradzāti tuos makro, ar maskom, kuras atdalātys ar `;`. Sadaļa `[*]` ir kotram failam.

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

Kotra makro rinda ir vīna nu itūs:

| Rinda | Kū tei dora |
|---|---|
| `PRINT 'text', n` | Īraksta tekstu `n` reižu; `n` var nūlaist |
| `GOTOXY x, y` | Puorvītoj kursoru iz rindys `y` kolonu `x`, obejis skaitūt nu 0 |
| `GOTOX x`, `GOTOY y` | Puorvītojas viņ iz kolonu voi viņ iz rindu |
| `MARK n`, `GOTO n` | Īstata marķīri `n` nu 1 da 9 voi puorīt iz jū |
| `Command, n` | Paleidž redaktora komandu `n` reižu |

`PRINT` tekstu raksta vīnkuoršuos pēdiņuos, i `''` tuos ir pēdiņa. Ora nu pēdiņu `^M` ir vadzeibys rokstzeime, itymā
gadīnī `Enter`, i `#13` ir rokstzeime, kura doda ar juos kodu.

Komandu raksta ar DOS Navigator vuordu, pīmāram `WordLeft`, `MoveUp` voi `DelChar`, voi ar juos vuordu failā
`keybindings.ini`, pīmāram `word_left`. Nazynoms vuords teik nūlaists, i jums pasoka, kurs tys ir.

Rinda, kura suokas ar `;`, ir komentars.
