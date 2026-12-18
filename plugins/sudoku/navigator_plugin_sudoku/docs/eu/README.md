# Sudoku

Bete sareta, errenkada guztietan, zutabe guztietan eta 3 × 3 karratu guztietan 1etik 9rako zifra bakoitza behin ager
dadin. Aukeratu `≡ > Jokoak > Sudoku`. Puzzle bakoitza berriz sortzen da, eta soluzio bakar bat du.

## Jokatzea

| Tekla | Zer egiten duen |
|---|---|
| Geziak | Kurtsorea mugitu (ertz batetik haratago, beste aldetik agertzen da) |
| `1`–`9` | Zifra idatzi; zifra bera berriro idatzita, ezabatu egiten da |
| `Del`, `Backspace`, `0` | Gelaxka hustu |
| `Ins`, `P` | Arkatz modua aktibatu edo desaktibatu: orduan zifrak ohar bihurtzen dira |
| `Alt+1`–`Alt+9` | Ohar bat, edozein modutan |
| `F3` | Aholku bat |
| `F6` | Egiaztatu |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Desegin / Berregin |
| `F2` | Puzzle berri bat |
| `F4` | Errekorrak |
| `F5` | Ezarpenak |
| `Esc` | Leihoa itxi |

Klik batek gelaxka bat hautatzen du. Puzzlearen beraren zifrak lodiz daude, eta ezin dira aldatu. Bere errenkadako,
zutabeko edo karratuko beste batekin talka egiten duen zifra gorriz erakusten da, eta kurtsorearen azpiko zifra duen
gelaxka oro markatzen da.

**Oharrak**: zifra txikiak gelaxka batean (gehienez hiru erakusten dira; saretaren azpiko lerroak kurtsorearen
gelaxkako guztiak zerrendatzen ditu). Zifra bat idazteak inguruko oharretatik kentzen du zifra hori.

**Aholkua** komandoak gelaxka bat betetzen du eta zergatik esaten du: bertan sartzen den zifra bakarra, edo zifra bati
bere errenkadan, zutabean edo karratuan geratzen zaion leku bakarra. **Egiaztatu** komandoak gaizki idatzitako gelaxkak
markatzen ditu, zure hurrengo mugimendura arte.

## Puzzle batera itzultzea

Itxi leihoa, edo irten Navigator-etik, puzzle bat amaitu gabe dagoela, eta hurrengoan Sudoku irekitzen duzunean utzi
zenuen bezala itzuliko da (oharrak, denbora eta guzti). `F2` sakatuta, berri bat hasten da horren ordez.

## Errekorrak

Zailtasun bakoitzeko hamar denbora onenak gordetzen dira. Aholku batekin ebatzitako puzzlea ez da sailkapenean
sartzen.

## Ezarpenak

| Zailtasuna | Ebazteko zer behar den |
|---|---|
| Erraza | Zifra bakar bat sartzen den gelaxkak soilik; gutxienez 36 zifra emanda |
| Ertaina | Baita errenkada, zutabe edo karratu batean leku bakarra geratzen zaien zifrak ere |
| Zaila | Hori baino gehiago: bikoteak, kateak edo zifra bat probatzea |

Ados botoiak puzzle berri bat sortzen du. `navigator.ini` fitxategian gordetzen da, `difficulty` gisa,
`[plugin_sudoku]` atalean.
