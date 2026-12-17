# Konteineriai ir Android

Konteinerių ir Android papildinys skydelyje atveria failus, esančius veikiančiame Docker arba Podman konteineryje arba
Android telefone ar planšetėje: juos galima naršyti, peržiūrėti ir redaguoti, o failus kopijuoti į ten ir iš ten su
`F5`. Jis taip pat atveria ten apvalkalą. Kiekvienas žingsnis paleidžia komandą: `docker exec`, `podman exec` arba
`adb shell`, todėl komanda turi būti įdiegta. Punktas, kurio komandos nėra, yra pilkas, o jo paaiškinimas nurodo, ką
įdiegti.

## Konteinerio ar įrenginio atvėrimas

`Įrankiai > Ryšys > Docker konteineris...`, *Podman konteineris...* arba *Android įrenginys (adb)...* (taip pat
dalyje *Ryšys* dėžėje `Alt+F1`/`Alt+F2`) atveria ryšių tvarkytuvę, tokią pat kaip kitų protokolų. Po jūsų išsaugotais
ryšiais ji išvardija tai, kas ten yra dabar: veikiančius konteinerius su jų atvaizdais arba prijungtus įrenginius su
jų modeliais. Pasirinkite vieną ir spauskite *Jungtis*. `Ctrl+R` perskaito sąrašą iš naujo, o *Naujas* išsaugo
pasirinktąjį kaip išsaugotą ryšį.

| Eilutė | Kas tai |
|---|---|
| *Konteineris* | Konteinerio vardas arba ID |
| *Naudotojas* | Kuriuo naudotoju vykdyti konteinerio viduje (`exec -u`). Tuščia reiškia paties konteinerio naudotoją |
| *Serijos nr.* | Įrenginio serijos numeris, kaip jį išvardija `adb devices`. Tinkle esantis įrenginys turi ir prievadą |
| *Katalogas* | Kur skydelis prasideda. Tuščia reiškia konteinerio darbinį katalogą arba `/sdcard` įrenginyje |

Iš komandų eilutės: `nav docker://web/srv`, `nav podman://box/` arba `nav adb://R58M123ABC/sdcard/DCIM`.

Įrenginyje turi būti įjungtas USB derinimas ir leistas šiam kompiuteriui. Įrenginys, kuris dar to neleido,
išvardijamas kaip *unauthorized*; leiskite tai įrenginyje ir bandykite dar kartą.

## Kas veikia

Peržiūra, redagavimas, kopijavimas į ten ir iš ten, katalogų kūrimas, pervadinimas, šalinimas, atributai ir saitai
veikia taip pat kaip serveryje. Kad konteinerio failus būtų galima perskaityti, jame reikia apvalkalo (`sh`) ir įprastų
įrankių (`ls`, `stat`, `cat`); konteinerio, sukurto be jų, atverti negalima, ir Navigator tai praneša. Jei konteineris
sustoja, kol yra rodomas, ryšys užveriamas ir skydelis grįžta į diską.

## Apvalkalas ten

`Įrankiai > Nuotolinis apvalkalas > Docker konteineris...`, *Podman konteineris...* arba *Android įrenginys (adb)...*
pasirenka vietą toje pačioje ryšių tvarkytuvėje ir atveria ten apvalkalą lange: `docker exec -it` su naudotojo
prisijungimo apvalkalu arba `adb shell`, pasirinktame kataloge. Langas užsiveria, kai apvalkalas baigiasi, ir lieka,
kai nepavyko pati komanda, kad galėtumėte perskaityti, kodėl.
