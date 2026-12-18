# PDF įrankiai

PDF įrankiai dirba su skydelyje pasirinktais PDF failais: pažymėtais arba tuo, ant kurio yra žymeklis. Jie yra
`Įrankiai > Papildiniai > PDF įrankiai`; *Pasukti puslapius* ir *Išskleisti puslapius* yra ir PDF failo kontekstiniame
meniu (skyriuje *Papildiniai*).

Kiekvienas naujas failas atsiranda šalia originalo, tame pačiame kataloge, ir esamas failas niekada neperrašomas: užimtas
vardas gauna numerį, pavyzdžiui, `merged (2).pdf`. Vienintelė išimtis yra *Pasukti puslapius* su *Pakeisti originalą*.
Failas įrašomas visas arba visai neįrašomas, o ilga operacija rodo savo eigą ir ją galima sustabdyti.

## Sujungti

`Sujungti...` sudeda pasirinktų PDF failų (dviejų ar daugiau) puslapius vieną po kito į naują failą. Lange jie išvardyti
ta tvarka, kuria eis jų puslapiai: perkelkite failą mygtukais *Aukštyn* ir *Žemyn* ir suteikite naujam failui vardą (iš
pradžių `merged.pdf`).

## Suskaidyti į puslapius

Kiekvienas kiekvieno pasirinkto PDF puslapis tampa atskiru failu: iš `report.pdf` gaunami `report-001.pdf`,
`report-002.pdf` ir t. t.

## Išskleisti puslapius

Klausia, kurių puslapių, tada įrašo juos nurodyta tvarka į naują failą, pavadintą pagal juos: `report-p1-3,5.pdf`.
Puslapiai nurodomi kaip spausdinimo dialoge: `1-3, 5, 8-` yra puslapiai nuo 1 iki 3, 5 puslapis ir puslapiai nuo 8 iki
galo; `3,1` padeda 3 puslapį prieš 1 puslapį.

## Pasukti puslapius

Klausia, kuriuos puslapius (iš pradžių visus) ir į kurią pusę: 90 laipsnių pagal laikrodžio rodyklę, 180 laipsnių ar
90 laipsnių prieš laikrodžio rodyklę. Rezultatas įrašomas į `report-rotated.pdf` arba, su *Pakeisti originalą*, ant
paties failo.

## Šifruoti ir iššifruoti

`Šifruoti...` du kartus paprašo slaptažodžio ir įrašo `report-encrypted.pdf`, kuris to slaptažodžio paprašys jį
atveriant. Jis naudoja AES-256, kai įdiegtas Python paketas `cryptography`; be jo naudojamas silpnesnis RC4, ir jums
apie tai pranešama.

`Iššifruoti...` paprašo pasirinktų šifruotų PDF failų slaptažodžio ir įrašo `report-decrypted.pdf` be jo.

PDF failo, kuriam reikia slaptažodžio, negalima sujungti, suskaidyti, iš jo išskleisti puslapių ar jo pasukti: pirmiausia
jį iššifruokite.
