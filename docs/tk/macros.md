# Makroslar

Navigator-da makroslaryň iki görnüşi bar: islendik ýerde ýazyp alyp, gaýtadan ýerine ýetirip bolýan düwme makroslary
we redaktor üçin faýlda ýazylan makroslar.

## Düwme makroslary

Düwme makrosy, siziň ýygnan zadyňyzyň ýazgysydyr. Olaryň dokuzy bar, 1-den 9-a çenli belgilenýär we bir sessiýadan
beýlekisine saklanýar.

| Düwme | Näme edýär |
|---|---|
| `Ctrl+J` `R` `1` -- `9` | Şol makrosa ýazmagy başlaýar |
| Ýazylyş wagtynda `Ctrl+J` `R` we islendik san | Ýazmagy duruzýar |
| `Ctrl+J` `1` -- `9` | Şol makrosy ýerine ýetirýär |

Düwmeleri yzly-yzyna basyň: `Ctrl+J`, soň `R`, soň san. Makros ýazylýan wagty sagadyň ýanynda `>MACRO<` görkezilýär.

Islendik penjirede ýa-da dialog penjiresinde ýygnan zatlaryňyzyň hemmesi we goýan zatlaryňyz ýazylýar. Dialog penjiresi
açyk bolsa ýazmagy başlamak ýa-da duruzmak mümkin däl, şonuň üçin penjiräni ýazmagy başlandan soň açyň we duruzmazdan öň
ýapyň.

Konsolda ýa-da buýruk penjiresinde programma işleýän wagty `Ctrl+J` şol programma gidýär.

## Redaktor makroslary

Redaktor makrosy, at berlen redaktor buýruklarynyň sanawydyr. [Redaktorda](editor.md) `Ctrl+J` `0` redaktirlenýän
faýl üçin makroslaryň sanawyny görkezýär we saýlanyňyzy ýerine ýetirýär.

Makroslar `macros.ini` faýlynda saklanýar, ony *Parametrler > Konfigurasiýa > Makro faýlyny düzetmek* açýar. Bölüm
makroslarynyň haýsy faýllar üçindigini `;` bilen aýrylan maskalar bilen görkezýär. `[*]` bölümi islendik faýl üçindir.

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

Makrosyň her setiri şulardan biridir:

| Setir | Näme edýär |
|---|---|
| `PRINT 'text', n` | Teksti `n` gezek ýazýar; `n` görkezilmese hem bolýar |
| `GOTOXY x, y` | Kursory `y` setiriň `x` sütüne geçirýär, ikisi hem 0-dan sanalýar |
| `GOTOX x`, `GOTOY y` | Diňe sütüne ýa-da diňe setire geçirýär |
| `MARK n`, `GOTO n` | `n` belgini goýýar (1-den 9-a çenli) ýa-da oňa geçýär |
| `Command, n` | Redaktor buýrugyny `n` gezek ýerine ýetirýär |

`PRINT` buýrugynda tekst ýekeje dyrnaklarda ýazylýar, olaryň içindäki `''` bir dyrnaklyk nyşandyr. Dyrnaklaryň daşynda
`^M` dolandyryjy nyşandyr, bu ýerde `Enter`, `#13` bolsa kody bilen berlen nyşandyr.

Buýruk DOS Navigator-yň ady bilen ýazylýar, meselem `WordLeft`, `MoveUp` ýa-da `DelChar`, ýa-da `keybindings.ini`-däki
ady bilen, meselem `word_left`. Näbelli at geçirilýär we size haýsy ekeni aýdylýar.

`;` bilen başlanýan setir bellikdir.
