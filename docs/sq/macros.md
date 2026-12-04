# Makrot

Navigator ka dy lloje makrosh: tastet që i regjistroni dhe i luani kudo, dhe makrot e shkruara në një skedar për
redaktuesin.

## Makrot e tasteve

Një makro tastesh është regjistrim i asaj që shtypni. Janë nëntë, të numëruara nga 1 deri në 9, dhe ruhen nga një
seancë te tjetra.

| Tasti | Çfarë bën |
|---|---|
| `Ctrl+J` `R` `1` deri `9` | Fillon regjistrimin në atë makro |
| `Ctrl+J` `R` dhe çdo shifër, gjatë regjistrimit | Ndalon regjistrimin |
| `Ctrl+J` `1` deri `9` | Luan atë makro |

Shtypni tastet njëri pas tjetrit: `Ctrl+J`, pastaj `R`, pastaj shifrën. Gjatë regjistrimit të një makroje, `>MACRO<`
shfaqet pranë orës.

Regjistrohet gjithçka që shtypni, si dhe ajo që ngjitni, në çdo dritare ose kuti dialogu. Regjistrimi nuk mund të
nisë ose të ndalet kur është e hapur një kuti dialogu, prandaj hapeni kutinë pasi të keni nisur regjistrimin dhe
mbylleni para se ta ndaloni.

Ndërsa një program po ekzekutohet në konsolë ose në një dritare komandash, `Ctrl+J` shkon te programi.

## Makrot e redaktuesit

Një makro e redaktuesit është një listë komandash të redaktuesit me një emër. `Ctrl+J` `0` në [redaktues](editor.md)
liston makrot për skedarin që po redaktohet dhe luan atë që zgjidhni.

Makrot ndodhen në `macros.ini`, të cilin e hap *Opsione > Konfigurimi > Redakto skedarin e makrove*. Një seksion
emëron skedarët për të cilët janë makrot e tij, me maska të ndara me `;`. Seksioni `[*]` vlen për çdo skedar.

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

Çdo rresht i një makroje është një nga këta:

| Rreshti | Çfarë bën |
|---|---|
| `PRINT 'text', n` | Shtyp tekstin, `n` herë; `n` mund të lihet jashtë |
| `GOTOXY x, y` | Lëviz kursorin te kolona `x` e rreshtit `y`, të dyja të numëruara nga 0 |
| `GOTOX x`, `GOTOY y` | Lëviz vetëm te kolona, ose vetëm te rreshti |
| `MARK n`, `GOTO n` | Vendos shenjën `n`, nga 1 deri në 9, ose shkon te ajo |
| `Command, n` | Ekzekuton një komandë të redaktuesit, `n` herë |

Në `PRINT`, teksti shkruhet në thonjëza të njëfishta, dhe `''` brenda tyre është një thonjëz. Jashtë thonjëzave `^M`
është një karakter kontrolli, këtu `Enter`, dhe `#13` është një karakter i dhënë me kodin e tij.

Një komandë shkruhet me emrin që i ka DOS Navigator, si `WordLeft`, `MoveUp` ose `DelChar`, ose me emrin e saj në
`keybindings.ini`, si `word_left`. Një emër i panjohur anashkalohet dhe ju thuhet cili ishte.

Një rresht që fillon me `;` është koment.
