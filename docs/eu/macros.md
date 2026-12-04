# Macroak

Navigator-ek bi macro mota ditu: edonon grabatu eta erreproduzitzen dituzun tekla-macroak, eta editorearentzat fitxategi
batean idatzitako macroak.

## Tekla-macroak

Tekla-macro bat idazten duzunaren grabazio bat da. Bederatzi daude, 1etik 9ra zenbakituta, eta saio batetik bestera
gordetzen dira.

| Tekla | Zer egiten duen |
|---|---|
| `Ctrl+J` `R` `1` eta `9` artean | Macro horretan grabatzen hasi |
| `Ctrl+J` `R` eta edozein zifra, grabatzen ari zarela | Grabatzeari utzi |
| `Ctrl+J` `1` eta `9` artean | Macro hori erreproduzitu |

Sakatu teklak banan-banan: `Ctrl+J`, gero `R`, gero zifra. Macro bat grabatzen ari den bitartean, `>MACRO<` agertzen da
erlojuaren ondoan.

Idazten duzun guztia grabatzen da, eta baita itsasten duzuna ere, edozein leihotan edo elkarrizketa-koadrotan.
Elkarrizketa-koadro bat irekita dagoenean ezin da grabaketa hasi edo gelditu; beraz, ireki koadroa grabatzen hasi ondoren
eta itxi gelditu aurretik.

Kontsolan edo komando-leiho batean programa bat exekutatzen ari denean, `Ctrl+J` programari doa.

## Editorearen macroak

Editorearen macro bat izena duen editore-komandoen zerrenda bat da. [Editorean](editor.md) `Ctrl+J` `0` sakatuz,
editatzen ari zaren fitxategiaren macroak zerrendatzen dira, eta aukeratzen duzuna exekutatzen da.

Macroak `macros.ini` fitxategian daude, eta *Aukerak > Konfigurazioa > Editatu makro-fitxategia* aukerak irekitzen du.
Atal batek bere macroak zein fitxategitarako diren esaten du, maskarak `;` bidez bereizita. `[*]` atala fitxategi
guztietarako da.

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

Macro baten lerro bakoitza hauetako bat da:

| Lerroa | Zer egiten duen |
|---|---|
| `PRINT 'text', n` | Testua idazten du, `n` aldiz; `n` kendu daiteke |
| `GOTOXY x, y` | Kurtsorea `y` lerroko `x` zutabera eramaten du, biak 0tik hasita zenbatuta |
| `GOTOX x`, `GOTOY y` | Zutabera bakarrik edo lerrora bakarrik eramaten du |
| `MARK n`, `GOTO n` | `n` marka ezartzen du, 1etik 9ra, edo horretara joaten da |
| `Command, n` | Editore-komando bat exekutatzen du, `n` aldiz |

`PRINT` komandoan testua kakotx sinpleen artean idazten da, eta haien barruan `''` kakotx bat da. Kakotxetatik kanpo
`^M` kontrol-karaktere bat da, hemen `Enter`, eta `#13` kodeaz emandako karaktere bat da.

Komando bat DOS Navigator-ek dion izenaz idazten da, hala nola `WordLeft`, `MoveUp` edo `DelChar`, edo
`keybindings.ini` fitxategiko izenaz, adibidez `word_left`. Ezagutzen ez den izen bat saltatu egiten da, eta zein den
esaten zaizu.

`;` karakterez hasten den lerroa iruzkin bat da.
