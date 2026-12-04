# Mga macro

May dalawang uri ng macro ang Navigator: mga key na nire-record mo at pinapatugtog saanman, at mga macro na isinulat sa
isang file para sa editor.

## Mga key macro

Ang key macro ay isang recording ng mga tina-type mo. May siyam, may numerong 1 hanggang 9, at napapanatili ang mga ito
mula sa isang session hanggang sa susunod.

| Key | Ano ang ginagawa nito |
|---|---|
| `Ctrl+J` `R` `1` hanggang `9` | Simulan ang pag-record sa macro na iyon |
| `Ctrl+J` `R` at anumang digit, habang nagre-record | Ihinto ang pag-record |
| `Ctrl+J` `1` hanggang `9` | I-play ang macro na iyon |

Pindutin ang mga key nang sunud-sunod: `Ctrl+J`, pagkatapos `R`, pagkatapos ang digit. Habang nire-record ang isang macro,
makikita ang `>MACRO<` sa tabi ng orasan.

Nire-record ang lahat ng tina-type mo, pati ang pini-paste mo, sa anumang window o dialog box. Hindi masisimulan o
mahihinto ang pag-record habang may bukas na dialog box, kaya buksan ang box pagkatapos magsimula at isara ito bago
huminto.

Habang may programang tumatakbo sa console o sa isang command window, napupunta sa programa ang `Ctrl+J`.

## Mga macro ng editor

Ang macro ng editor ay isang listahan ng mga utos ng editor na may pangalan. Ang `Ctrl+J` `0` sa [editor](editor.md) ay
naglilista ng mga macro para sa file na ine-edit at pine-play ang pipiliin mo.

Nasa `macros.ini` ang mga macro, na binubuksan ng *Mga opsyon > Configuration > I-edit ang macro file*. Pinangangalanan ng
isang seksyon ang mga file na para sa mga macro nito, gamit ang mga mask na pinaghihiwalay ng `;`. Ang seksyong `[*]`
ay para sa bawat file.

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

Ang bawat linya ng macro ay isa sa mga ito:

| Linya | Ano ang ginagawa nito |
|---|---|
| `PRINT 'text', n` | Tina-type ang teksto, `n` beses; maaaring iwan ang `n` |
| `GOTOXY x, y` | Inililipat ang cursor sa column `x` ng linyang `y`, parehong binibilang mula 0 |
| `GOTOX x`, `GOTOY y` | Lumilipat sa column lamang, o sa linya lamang |
| `MARK n`, `GOTO n` | Nagtatakda ng marker `n`, mula 1 hanggang 9, o pumupunta rito |
| `Command, n` | Nagpapatakbo ng utos ng editor, `n` beses |

Sa `PRINT`, isinusulat ang teksto sa loob ng single quote, at ang `''` sa loob nito ay isang quote. Sa labas ng mga
quote, ang `^M` ay isang control character, dito ay `Enter`, at ang `#13` ay isang character na ibinigay ng code nito.

Isinusulat ang utos sa pangalang ibinigay dito ng DOS Navigator, tulad ng `WordLeft`, `MoveUp` o `DelChar`, o sa
pangalan nito sa `keybindings.ini`, tulad ng `word_left`. Nilalaktawan ang pangalang hindi kilala, at sasabihin sa iyo
kung alin.

Ang linyang nagsisimula sa `;` ay komento.
