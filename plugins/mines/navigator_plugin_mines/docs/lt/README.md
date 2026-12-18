# Minos

Minų lauko žaidimas: kai kuriuose lauko langeliuose slepiasi minos. Atidarykite visus langelius, kurie nėra minos;
atidarytas langelis rodo, kiek minų jį liečia. Atidarius miną, žaidimas pralaimėtas. Pasirinkite
`≡ > Žaidimai > Minų ieškotojas`.

## Žaidimas

Pirmasis jūsų langelis niekada nėra mina, ir jis atidaro sritį, nuo kurios galima pradėti. Langelis, aplink kurį nėra
minų, atidaro ir savo kaimynus. Langelį, dėl kurio esate tikri, pažymėkite vėliavėle; skaitiklis virš lauko rodo
likusias minas, atėmus jūsų vėliavėles.

| Pelė | Ką daro |
|---|---|
| Kairysis mygtukas | Atidaro langelį. Ant atidaryto skaičiaus, kurio visos vėliavėlės padėtos, atidaro visus kitus aplink jį esančius langelius |
| Dešinysis mygtukas | Pažymi langelį vėliavėle; dar kartą – klaustuku (žr. Nustatymai); dar kartą – nieko |
| Vidurinis mygtukas | Atidaro aplink atidarytą skaičių, kaip ant jo daro kairysis mygtukas |

| Klavišas | Ką daro |
|---|---|
| Rodyklės, `Home`, `End`, `PgUp`, `PgDn` | Perkelia žymeklį |
| `Space`, `Enter` | Atidaro langelį arba aplink atidarytą skaičių |
| `F`, `Ins` | Vėliavėlė, klaustukas, nieko |
| `F2` | Naujas žaidimas |
| `F4` | Geriausi laikai |
| `F5` | Nustatymai |
| `Esc` | Uždaro langą |

Laikrodis pradeda eiti nuo pirmojo langelio ir sustoja, kol esate kitame lange.

## Geriausi laikai

Kiekvienam laukui saugoma dešimt geriausių laikų. Laikas, pakankamai geras patekti į sąrašą, paprašo jūsų vardo.

## Nustatymai

| Pasirinkimas | Ką daro |
|---|---|
| Laukas | Pradedantysis (9 × 9, 10 minų), Vidutinis (16 × 16, 40 minų), Ekspertas (30 × 16, 99 minos) arba Savas |
| Plotis, Aukštis, Minos | Savas laukas: nuo 5 iki 30 pločio, nuo 5 iki 16 aukščio, bent viena mina ir vienas laisvas langelis |
| Klaustukai | Antrasis dešinysis spustelėjimas ant vėliavėlės padeda klaustuką; išjungus – nuima vėliavėlę |

OK pradeda naują žaidimą. Jie saugomi `navigator.ini` skyriuje `[plugin_mines]`.
