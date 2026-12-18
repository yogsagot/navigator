# Muzika

Muzikos papildinys skaito jūsų dainų žymas -- MP3, FLAC, Ogg, Opus, M4A ir kitų --, rodo jas skydeliuose, pervadina
dainas pagal jas ir jas keičia.

## Skydeliuose

Langas *Stulpelių sąranka* (`Alt+K`) detaliam rodiniui siūlo stulpelius *Atlikėjas*, *Albumas*, *Pavadinimas*, *Takelis*
(`3/12`) ir *Trukmė* (`3:45`); iš pradžių visi išjungti. `Alt+B` (rikiavimo tvarka) siūlo *pagal albumą ir takelį*:
pagal albumo atlikėją, albumą, diską ir takelį, ta tvarka, kuria grojamas albumas.

Dainos skaitomos tik tada, kai rodomas kuris nors iš šių stulpelių arba skydelis surikiuotas pagal albumą, todėl
kataloge, kuriame jų nenaudojate, tai nieko nekainuoja.

## Pervadinti pagal žymas

Pažymėkite dainas ir pasirinkite `Įrankiai > Papildiniai > Muzikos žymos > Pervadinti pagal žymas...` (yra ir
`Failas > Pervadinimo įrankiai`). Atsiveria grupinio pervadinimo langas (`Alt+A`), kuriame kiekvienos dainos žymos yra
vardo kaukės laukai, pradedant `[F:track] - [F:title]`: `track01.mp3` tampa `01 - Hells Bells.mp3`. Keiskite kaukę,
kaip norite:

| Laukas | Ką jis įrašo |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Atlikėją, albumo atlikėją |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albumą, dainos pavadinimą, jos žanrą |
| `[F:track]`, `[F:disc]` | Takelio numerį, dviejų skaitmenų (`03`); disko numerį |
| `[F:year]` | Metus |

`/` žymoje (`AC/DC`) tampa `_`, o daina be žymos tą lauką palieka tuščią. Visa, ką langas daro, veikia ir čia:
kiekvieno naujo vardo peržiūra, patikrinimai ir `Ctrl+Z`.

## Keisti žymas

`Įrankiai > Papildiniai > Muzikos žymos > Keisti žymas...` arba *Muzika: keisti žymas...* dainos kontekstiniame meniu
(skyriuje *Papildiniai*) rodo pavadinimą, atlikėją, albumą, albumo atlikėją, metus, takelį, diską ir žanrą. Kai
pažymėtos kelios dainos, laukas rodo tai, kas visoms bendra, ir yra tuščias, kur jos skiriasi: įrašomi tik jūsų
pakeisti laukai, į kiekvieną pažymėtą dainą. Ištuštinus lauką, kurį turėjo visos, ta žyma pašalinama.

Dainos įrašomos atskiroje gijoje, o kai jų daug, rodomas eigos langas. `Failas > Anuliuoti` (`Ctrl+Z`) grąžina senas
žymas.

Papildiniui reikia Python paketo `mutagen`; be jo komandos yra pilkos ir pasako kodėl.
