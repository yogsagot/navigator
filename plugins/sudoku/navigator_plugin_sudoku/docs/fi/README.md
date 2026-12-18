# Sudoku

Täytä ruudukko niin, että jokaisella rivillä, jokaisessa sarakkeessa ja jokaisessa 3 × 3 -lohkossa on numerot 1–9
kukin kerran. Valitse `≡ > Pelit > Sudoku`. Jokainen tehtävä luodaan uutena, ja sillä on täsmälleen yksi ratkaisu.

## Pelaaminen

| Näppäin | Mitä se tekee |
|---|---|
| Nuolet | Siirtävät kohdistinta (reunan yli se jatkaa toiselta puolelta) |
| `1`–`9` | Syöttää numeron; sama numero uudelleen tyhjentää sen |
| `Del`, `Backspace`, `0` | Tyhjentää ruudun |
| `Ins`, `P` | Lyijykynätila päälle tai pois: numerot ovat silloin muistiinpanoja |
| `Alt+1`–`Alt+9` | Muistiinpano, kummassa tahansa tilassa |
| `F3` | Vihje |
| `F6` | Tarkista |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Kumoa / Tee uudelleen |
| `F2` | Uusi tehtävä |
| `F4` | Parhaat ajat |
| `F5` | Asetukset |
| `Esc` | Sulje ikkuna |

Napsautus valitsee ruudun. Tehtävän omat numerot ovat lihavoituja, eikä niitä voi muuttaa. Numero, joka on
ristiriidassa toisen kanssa samalla rivillä, samassa sarakkeessa tai samassa lohkossa, näytetään punaisena, ja jokainen
ruutu, jossa on kohdistimen kohdalla oleva numero, merkitään.

**Muistiinpanot**: pieniä numeroita ruudussa (enintään kolme näytetään; ruudukon alla oleva rivi luettelee kaikki
kohdistimen ruudun muistiinpanot). Numeron syöttäminen poistaa sen ympäröivien ruutujen muistiinpanoista.

**Vihje** täyttää yhden ruudun ja kertoo miksi: ainoa siihen sopiva numero tai numeron ainoa jäljellä oleva paikka sen
rivillä, sarakkeessa tai lohkossa. **Tarkista** merkitsee väärin syötetyt ruudut seuraavaan siirtoosi asti.

## Palaaminen tehtävään

Jos suljet ikkunan tai lopetat Navigatorin, kun tehtävä on kesken, se palaa sellaisena kuin jätit sen (muistiinpanot,
aika ja kaikki), kun seuraavan kerran avaat Sudokun. `F2` aloittaa sen sijaan uuden.

## Parhaat ajat

Kunkin vaikeustason kymmenen parasta aikaa säilytetään. Vihjeen avulla ratkaistua tehtävää ei oteta listalle.

## Asetukset

| Vaikeustaso | Mitä ratkaiseminen vaatii |
|---|---|
| Helppo | Vain ruutuja, joihin sopii yksi ainoa numero; vähintään 36 annettua numeroa |
| Keskitaso | Myös numeroita, joilla on rivillä, sarakkeessa tai lohkossa enää yksi paikka |
| Vaikea | Enemmän: pareja, ketjuja tai numeron kokeilemista |

OK luo uuden tehtävän. Vaikeustaso tallennetaan `navigator.ini`-tiedoston osioon `[plugin_sudoku]` avaimena
`difficulty`.
