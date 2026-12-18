# Madu

Juhtige madu mööda välja toiduni. Iga suutäis teeb ta ühe võrra pikemaks ja annab punkte; seina või iseenda
sisse sõitmine lõpetab mängu. Valige `≡ > Mängud > Madu`.

## Mängimine

Mäng ootab esimest noolklahvi. Seejärel liigub madu edasi sinnapoole, kuhu teda viimati pöörati:

| Klahv | Mida see teeb |
|---|---|
| Nooled | Pööravad. Kaks kiiret pööret jäetakse mõlemad meelde, nii et järsk tagasipööre õnnestub; otse tagasi pööramist eiratakse |
| `Space`, `F3` | Paus või jätkamine (ka nool jätkab) |
| `F2` | Uus mäng |
| `F4` | Parimad tulemused |
| `F5` | Seaded |
| `Esc` | Sulgeb akna |

Mäng läheb ise pausile alati, kui lähete teise aknasse. Skoor, mao pikkus, kiirus ja senine parim skoor on näha
välja kohal. Täitke kogu väli ja te võidate.

## Punktid

Suutäis annab nii palju punkte, kui suur on kiirus (1 kuni 9), seintega kaks korda rohkem: kiiremad ja raskemad
mängud annavad rohkem punkte.

## Parimad tulemused

Alles hoitakse kümme parimat mängu, seintega ja seinteta eraldi. Mäng, mis on loendi jaoks piisavalt hea, küsib teie
nime.

## Seaded

| Valik | Mida see teeb |
|---|---|
| Kiirus | 1 (kõige aeglasem) kuni 9 |
| Seinad | Sees: välja serv lõpetab mängu. Väljas: madu tuleb välja vastasküljelt (ja saab pool punktidest) |

OK alustab uue mängu. Mõlemad hoitakse failis `navigator.ini` jaotises `[plugin_snake]` (`speed`, `walls`).
