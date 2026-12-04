# Fjölvar

Navigator hefur tvær gerðir fjölva: lykla sem þú tekur upp og spilar hvar sem er, og fjölva sem eru skrifaðir í skrá
fyrir ritilinn.

## Lyklafjölvar

Lyklafjölvi er upptaka á því sem þú slærð inn. Þeir eru níu, númeraðir 1 til 9, og varðveitast milli lota.

| Lykill | Hvað hann gerir |
|---|---|
| `Ctrl+J` `R` `1` til `9` | Hefja upptöku í þann fjölva |
| `Ctrl+J` `R` og hvaða tölustafur sem er, meðan tekið er upp | Stöðva upptöku |
| `Ctrl+J` `1` til `9` | Spila þann fjölva |

Ýttu á lyklana hvern á eftir öðrum: `Ctrl+J`, síðan `R`, síðan tölustafinn. Meðan fjölvi er tekinn upp birtist
`>MACRO<` við hliðina á klukkunni.

Allt sem þú slærð inn er tekið upp, og það sem þú límir, í hvaða glugga sem er. Ekki er hægt að hefja eða stöðva
upptöku meðan svargluggi er opinn, svo opnaðu gluggann eftir að upptaka hefst og lokaðu honum áður en þú stöðvar hana.

Meðan forrit er í gangi í skipanaglugganum eða í skipanaglugga þess fer `Ctrl+J` til forritsins.

## Fjölvar ritilsins

Fjölvi ritilsins er listi yfir skipanir ritilsins með nafni. `Ctrl+J` `0` í [ritlinum](editor.md) sýnir lista yfir
fjölvana fyrir skrána sem verið er að breyta og spilar þann sem þú velur.

Fjölvarnir eru í `macros.ini`, sem *Valkostir > Uppsetning > Breyta fjölvaskrá* opnar. Kafli nefnir skrárnar sem
fjölvar hans eru fyrir, með grímum aðgreindum með `;`. Kaflinn `[*]` á við um allar skrár.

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

Hver lína í fjölva er ein af þessum:

| Lína | Hvað hún gerir |
|---|---|
| `PRINT 'text', n` | Slær inn textann `n` sinnum; má sleppa `n` |
| `GOTOXY x, y` | Færir bendilinn í dálk `x` í línu `y`, hvort tveggja talið frá 0 |
| `GOTOX x`, `GOTOY y` | Færir aðeins í dálkinn, eða aðeins í línuna |
| `MARK n`, `GOTO n` | Setur merki `n`, frá 1 til 9, eða fer á það |
| `Command, n` | Keyrir skipun ritilsins `n` sinnum |

Í `PRINT` er texti skrifaður innan einfaldra gæsalappa og `''` innan þeirra er ein gæsalappa. Utan gæsalappa er `^M`
stýristafur, hér `Enter`, og `#13` er stafur gefinn með kóða sínum.

Skipun er skrifuð með heiti DOS Navigator á henni, svo sem `WordLeft`, `MoveUp` eða `DelChar`, eða með heiti hennar í
`keybindings.ini`, svo sem `word_left`. Heiti sem er ekki þekkt er sleppt og þér er sagt hvert það var.

Lína sem byrjar á `;` er athugasemd.
