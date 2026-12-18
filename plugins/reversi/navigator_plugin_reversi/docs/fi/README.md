# Reversi

Lautapeli kahdelle puolelle, tummille ja vaaleille. Pelaa tietokonetta vastaan tai toista ihmistä vastaan samalla
näppäimistöllä. Valitse `≡ > Pelit > Reversi`.

## Säännöt

Jokainen siirto asettaa omanvärisesi nappulan tyhjään ruutuun niin, että se saartaa suoran rivin (vaakasuoran,
pystysuoran tai vinottaisen) vastapuolen nappuloita itsensä ja toisen oman nappulasi väliin. Jokainen saarrettu
nappula kääntyy sinun värisiksesi. Tummat aloittavat. Puoli, jolla ei ole siirtoa, passaa; kun kumpikaan puoli ei
voi siirtää, peli päättyy ja voittaja on se puoli, jolla on enemmän nappuloita.

## Pelaaminen

Ruudut, joihin voit siirtää, on merkitty pienellä pisteellä.

| Näppäin | Mitä se tekee |
|---|---|
| Nuolet | Siirtävät kohdistinta |
| `Enter`, `Space` | Pelaa kohdistimen ruutuun |
| `Ctrl+Z`, `Alt+Backspace` | Kumoa: tietokonetta vastaan omaan edelliseen siirtoosi asti |
| `F2` | Uusi peli |
| `F4` | Tuloksesi tietokonetta vastaan |
| `F5` | Asetukset |
| `Esc` | Sulje ikkuna |

Ruudun napsauttaminen pelaa siihen. Kummankin puolen nappulat lasketaan laudan yläpuolella. Sen alla ikkuna kertoo,
kenen vuoro on, mihin ruutuun tietokone pelasi, milloin jompikumpi puoli passaa ja kuka voitti. Tietokoneen viimeinen
siirto näytetään eri värillä.

## Tulokset

Tietokonetta vastaan voitetut, hävityt ja tasapeliin päättyneet pelisi säilytetään kullekin tasolle erikseen.

## Asetukset

| Valinta | Mitä se tekee |
|---|---|
| Vastustaja | Tietokone tai Toinen ihminen (pelaatte vuorotellen samalla näppäimistöllä) |
| Taso | Helppo (katsoo yhden siirron eteenpäin eikä ole aina oikeassa), Normaali (kolme siirtoa eteenpäin), Vahva (miettii enintään sekunnin siirtoa kohden niin pitkälle kuin ehtii) |
| Pelaat | Tummat, jotka aloittavat, tai Vaaleat |

OK aloittaa uuden pelin. Asetukset tallennetaan `navigator.ini`-tiedostoon osioon `[plugin_reversi]`.
