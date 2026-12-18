# Miinid

Miiniväljamäng: mõned välja ruudud peidavad miini. Avage kõik ruudud, mis pole miinid; avatud ruut näitab, mitu
miini teda puudutab. Kui avate miini, on mäng kaotatud. Valige `≡ > Mängud > Miinid`.

## Mängimine

Teie esimene ruut pole kunagi miin ja avab ala, millest alustada. Ruut, mille ümber pole miine, avab ka oma naabrid.
Märkige ruut, milles olete kindel, lipuga; välja kohal olev loendur näitab järelejäänud miine, millest on lahutatud
teie lipud.

| Hiir | Mida see teeb |
|---|---|
| Vasak nupp | Avab ruudu. Avatud numbril, mille kõik lipud on paigas, avab kõik teised selle ümber olevad ruudud |
| Parem nupp | Paneb ruudule lipu; uuesti küsimärgi (vt Seaded); uuesti ei midagi |
| Keskmine nupp | Avab avatud numbri ümbruse, nagu vasak nupp seda numbril teeb |

| Klahv | Mida see teeb |
|---|---|
| Nooled, `Home`, `End`, `PgUp`, `PgDn` | Liigutavad kursorit |
| `Space`, `Enter` | Avab ruudu või avatud numbri ümbruse |
| `F`, `Ins` | Lipp, küsimärk, ei midagi |
| `F2` | Uus mäng |
| `F4` | Parimad ajad |
| `F5` | Seaded |
| `Esc` | Sulgeb akna |

Kell hakkab käima esimese ruuduga ja seisab, kui olete teises aknas.

## Parimad ajad

Iga välja kohta hoitakse alles kümme parimat aega. Aeg, mis on loendi jaoks piisavalt hea, küsib teie nime.

## Seaded

| Valik | Mida see teeb |
|---|---|
| Väli | Algaja (9 × 9, 10 miini), Keskmine (16 × 16, 40 miini), Ekspert (30 × 16, 99 miini) või Oma |
| Laius, Kõrgus, Miinid | Oma väli: 5 kuni 30 laiust, 5 kuni 16 kõrgust, vähemalt üks miin ja üks vaba ruut |
| Küsimärgid | Teine paremklõps lipul teeb sellest küsimärgi; väljas olles eemaldab see lipu |

OK alustab uue mängu. Seaded hoitakse failis `navigator.ini` jaotises `[plugin_mines]`.
