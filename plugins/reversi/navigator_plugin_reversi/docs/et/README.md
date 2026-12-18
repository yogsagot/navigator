# Reversi

Lauamäng kahele poolele, tumedatele ja heledatele. Mängige arvuti vastu või teise inimese vastu samal klaviatuuril.
Valige `≡ > Mängud > Reversi`.

## Reeglid

Iga käik paneb teie värvi nupu tühjale ruudule nii, et see sulgeb sirge rea (rõhtsa, püstise või diagonaalse)
vastaspoole nuppe enda ja teise teie nupu vahele. Iga suletud nupp pööratakse teie värvi. Esimesena käivad
tumedad. Pool, kellel pole käiku, jätab vahele; kui kumbki pool ei saa käia, on mäng läbi ja võidab pool, kellel on
rohkem nuppe.

## Mängimine

Ruudud, kuhu saate käia, on märgitud väikese täpiga.

| Klahv | Mida see teeb |
|---|---|
| Nooled | Liigutavad kursorit |
| `Enter`, `Space` | Käib kursori ruudule |
| `Ctrl+Z`, `Alt+Backspace` | Võta tagasi: arvuti vastu kuni teie viimase käiguni |
| `F2` | Uus mäng |
| `F4` | Teie tulemused arvuti vastu |
| `F5` | Seaded |
| `Esc` | Sulgeb akna |

Klõps ruudul käib sinna. Kummagi poole nupud loetakse laua kohal kokku. Laua all ütleb aken, kelle käik on, millisele
ruudule arvuti käis, millal pool jätab vahele ja kes võitis. Arvuti viimast käiku näidatakse teist värvi.

## Tulemused

Arvuti vastu võidetud, kaotatud ja viiki jäänud mänge hoitakse alles iga tugevuse kohta eraldi.

## Seaded

| Valik | Mida see teeb |
|---|---|
| Vastane | Arvuti või Teine inimene (käite klaviatuuril kordamööda) |
| Tugevus | Kerge (vaatab ühe käigu ette ega käi alati õigesti), Tavaline (kolm käiku ette), Tugev (mõtleb kuni sekundi käigu kohta, nii kaugele ette kui jõuab) |
| Mängite | Tumedad, kes käivad esimesena, või Heledad |

OK alustab uue mängu. Seaded hoitakse failis `navigator.ini` jaotises `[plugin_reversi]`.
