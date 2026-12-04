# Macrouri

Navigator are două feluri de macrouri: taste pe care le înregistrați și le redați oriunde, și macrouri scrise într-un
fișier pentru editor.

## Macrouri de taste

Un macro de taste este o înregistrare a ceea ce tastați. Există nouă, numerotate de la 1 la 9, și sunt păstrate de la
o sesiune la alta.

| Tastă | Ce face |
|---|---|
| `Ctrl+J` `R` `1` până la `9` | Începe înregistrarea în acel macro |
| `Ctrl+J` `R` și orice cifră, în timpul înregistrării | Oprește înregistrarea |
| `Ctrl+J` `1` până la `9` | Redă acel macro |

Apăsați tastele una după alta: `Ctrl+J`, apoi `R`, apoi cifra. Cât timp se înregistrează un macro, lângă ceas este
afișat `>MACRO<`.

Se înregistrează tot ce tastați, precum și ce lipiți, în orice fereastră sau casetă de dialog. Înregistrarea nu poate
fi pornită sau oprită cât timp este deschisă o casetă de dialog, așa că deschideți caseta după ce porniți și închideți-o
înainte de a opri.

Cât timp rulează un program în consolă sau într-o fereastră de comandă, `Ctrl+J` merge la program.

## Macrouri de editor

Un macro de editor este o listă de comenzi ale editorului, cu un nume. `Ctrl+J` `0` în [editor](editor.md) enumeră
macrourile pentru fișierul editat și îl redă pe cel ales.

Macrourile se află în `macros.ini`, pe care îl deschide *Opțiuni > Configurare > Editare fișier macro*. O secțiune
numește fișierele pentru care sunt macrourile ei, cu măști separate prin `;`. Secțiunea `[*]` este pentru toate
fișierele.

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

Fiecare linie a unui macro este una dintre acestea:

| Linie | Ce face |
|---|---|
| `PRINT 'text', n` | Tastează textul de `n` ori; `n` poate lipsi |
| `GOTOXY x, y` | Mută cursorul în coloana `x` a liniei `y`, ambele numărate de la 0 |
| `GOTOX x`, `GOTOY y` | Mută doar în coloană, sau doar pe linie |
| `MARK n`, `GOTO n` | Plasează marcajul `n`, de la 1 la 9, sau merge la el |
| `Command, n` | Execută o comandă a editorului de `n` ori |

În `PRINT`, textul se scrie între apostrofuri, iar `''` între ele înseamnă un apostrof. În afara apostrofurilor, `^M`
este un caracter de control, aici `Enter`, iar `#13` este un caracter dat prin codul său.

O comandă se scrie cu numele pe care i-l dă DOS Navigator, cum ar fi `WordLeft`, `MoveUp` sau `DelChar`, sau cu numele
ei din `keybindings.ini`, cum ar fi `word_left`. Un nume necunoscut este sărit și vi se spune care.

O linie care începe cu `;` este un comentariu.
