# Sudoku

Täitke ruudustik nii, et igas reas, igas veerus ja igas 3 × 3 plokis oleksid numbrid 1 kuni 9, igaüks ühe korra.
Valige `≡ > Mängud > Sudoku`. Iga mõistatus luuakse uuesti ja sellel on täpselt üks lahendus.

## Mängimine

| Klahv | Mida see teeb |
|---|---|
| Nooled | Liigutavad kursorit (üle serva minnes jätkab see teiselt poolt) |
| `1`–`9` | Sisestab numbri; sama number uuesti kustutab selle |
| `Del`, `Backspace`, `0` | Tühjendab ruudu |
| `Ins`, `P` | Lülitab pliiatsirežiimi sisse või välja: numbritest saavad siis märkmed |
| `Alt+1`–`Alt+9` | Märge, kummaski režiimis |
| `F3` | Vihje |
| `F6` | Kontrolli |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Võta tagasi / Tee uuesti |
| `F2` | Uus mõistatus |
| `F4` | Parimad ajad |
| `F5` | Seaded |
| `Esc` | Sulgeb akna |

Klõps valib ruudu. Mõistatuse enda numbrid on paksus kirjas ja neid ei saa muuta. Numbrit, mis läheb vastuollu mõne
teisega oma reas, veerus või plokis, näidatakse punasena, ja märgitakse iga ruut, milles on kursori all olev number.

**Märkmed**: väikesed numbrid ruudus (näidatakse kuni kolm; ruudustiku all olev rida loetleb kõik kursori ruudu
märkmed). Numbri sisestamine eemaldab selle ümbritsevate ruutude märkmetest.

**Vihje** täidab ühe ruudu ja ütleb, miks: ainus number, mis sinna sobib, või ainus koht, mis numbrile tema reas, veerus
või plokis on jäänud. **Kontrolli** märgib valesti sisestatud ruudud kuni teie järgmise käiguni.

## Mõistatuse juurde naasmine

Kui sulgete akna või väljute Navigatorist pooleli oleva mõistatusega, tuleb see järgmine kord Sudoku avamisel tagasi
just sellisena, nagu selle jätsite (märkmed, aeg ja kõik). `F2` alustab selle asemel uue.

## Parimad ajad

Iga raskuse kohta hoitakse alles kümme parimat aega. Vihjega lahendatud mõistatust pingeritta ei arvata.

## Seaded

| Raskus | Mida lahendamine nõuab |
|---|---|
| Kerge | Ainult ruudud, kuhu sobib üksainus number; vähemalt 36 antud numbrit |
| Keskmine | Ka numbrid, millele on reas, veerus või plokis jäänud üks koht |
| Raske | Enamat: paarid, ahelad või numbri proovimine |

OK loob uue mõistatuse. Raskus hoitakse failis `navigator.ini` jaotises `[plugin_sudoku]` võtmena `difficulty`.
