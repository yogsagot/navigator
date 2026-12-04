# Makrod

Navigatoris on kahte liiki makrosid: klahvimakrod, mida salvestate ja esitate kõikjal, ning redaktori jaoks failis
kirjutatud makrod.

## Klahvimakrod

Klahvimakro on teie trükitu salvestis. Neid on üheksa, numbritega 1 kuni 9, ja need säilivad ühest seansist teise.

| Klahv | Mida teeb |
|---|---|
| `Ctrl+J` `R` `1` kuni `9` | Alustab salvestamist sellesse makrosse |
| `Ctrl+J` `R` ja suvaline number salvestamise ajal | Lõpetab salvestamise |
| `Ctrl+J` `1` kuni `9` | Esitab selle makro |

Vajutage klahve üksteise järel: `Ctrl+J`, siis `R`, siis number. Makro salvestamise ajal on kella kõrval näha
`>MACRO<`.

Salvestatakse kõik, mida trükite, ja see, mida kleebite, mis tahes aknas või dialoogiaknas. Salvestamist ei saa
alustada ega lõpetada, kui dialoogiaken on avatud, seega avage aken pärast salvestamise algust ja sulgege see enne
lõpetamist.

Kui konsoolis või käsuaknas töötab programm, läheb `Ctrl+J` sellele programmile.

## Redaktori makrod

Redaktori makro on nimega redaktori käskude loend. `Ctrl+J` `0` [redaktoris](editor.md) loetleb muudetava faili
makrod ja esitab valitud makro.

Makrod asuvad failis `macros.ini`, mille avab *Valikud > Konfiguratsioon > Muuda makrode faili*. Sektsioon nimetab
failid, mille jaoks selle makrod on, maskidega, mis on eraldatud märgiga `;`. Sektsioon `[*]` on kõigi failide
jaoks.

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

Makro iga rida on üks järgmistest:

| Rida | Mida teeb |
|---|---|
| `PRINT 'text', n` | Trükib teksti `n` korda; `n` võib ära jätta |
| `GOTOXY x, y` | Viib kursori rea `y` veergu `x`, mõlemad loetakse nullist |
| `GOTOX x`, `GOTOY y` | Viib ainult veergu või ainult reale |
| `MARK n`, `GOTO n` | Seab märgi `n`, vahemikus 1 kuni 9, või läheb selle juurde |
| `Command, n` | Käivitab redaktori käsu `n` korda |

Käsus `PRINT` kirjutatakse tekst ülakomade vahele ja `''` nende sees on ülakoma. Väljaspool ülakomasid on `^M`
juhtmärk, siin `Enter`, ja `#13` on koodiga antud märk.

Käsk kirjutatakse DOS Navigatori antud nimega, näiteks `WordLeft`, `MoveUp` või `DelChar`, või nimega failis
`keybindings.ini`, näiteks `word_left`. Tundmatu nimi jäetakse vahele ja teile öeldakse, milline.

Rida, mis algab märgiga `;`, on kommentaar.
