# Nuotraukos

Nuotraukų papildinys skydeliuose rodo, ką sako paveikslėlio EXIF, pervadina paveikslėlius pagal tai, kada jie
nufotografuoti, ir pakeičia daug paveikslėlių iš karto. Jam reikia Pillow, Python vaizdų bibliotekos
(`pip install Pillow`); be jos komandos yra pilkos ir tai pasako.

## Skydeliuose

Langas *Stulpelių sąranka* (`Alt+K`) detaliam rodiniui siūlo tris stulpelius, iš pradžių išjungtus:

| Stulpelis | Ką jis rodo |
|---|---|
| *Nufotografuota* | Kada paveikslėlis nufotografuotas, kaip užrašė fotoaparatas |
| *Fotoaparatas* | Fotoaparato gamintoją ir modelį |
| *Pikseliai* | Jo plotį ir aukštį taip, kaip jis matomas (paveikslėlis, kurį fotoaparatas užrašė kaip pasuktą, rodomas pasuktas) |

`Alt+B` (rikiavimo tvarka) siūlo *pagal fotografavimo datą*: paveikslėliai nuo seniausio, po jų failai, kurie nesako,
kada jie nufotografuoti.

Paveikslėliai skaitomi tik tada, kai rodomas kuris nors iš šių stulpelių arba skydelis surikiuotas pagal fotografavimo
datą, todėl kataloge, kuriame jų nenaudojate, papildinys nieko nekainuoja. Skaitomi JPEG, TIFF, PNG, WebP ir (su Pillow
papildiniais jiems) HEIC ir AVIF paveikslėliai.

## Pervadinimas pagal fotografavimo datą

Pažymėkite paveikslėlius ir pasirinkite `Įrankiai > Papildiniai > Nuotraukos (EXIF) > Pervadinti pagal fotografavimo datą...`
arba tą patį punktą paveikslėlio kontekstiniame meniu (skyriuje *Papildiniai*). Atsiveria grupinio pervadinimo langas
(`Alt+A`), kuriame kiekvieno paveikslėlio fotografavimo data yra jo laikas, o vardo kaukė yra `[Y]-[M]-[D]_[h][m][s]`,
todėl `IMG_4021.jpg` tampa `2026-07-14_183302.jpg`. Visa, ką langas daro, veikia ir čia: keiskite kaukę
(`[Y][M][D]_[C:3]`, `[N]_[Y]`...), peržiūrėkite kiekvieną naują vardą, kol dar niekas nepervadinta, ir atšaukite
pervadinimą su `Ctrl+Z`. Paveikslėlis, kuris nesako, kada nufotografuotas, naudoja savo failo laiką.

Kaukė, nuo kurios čia pradėjote, neišsaugoma kaip paties lango kaukė: kitas `Alt+A` prasideda nuo to, ką ten naudojote
paskutinį kartą.

## Paveikslėlių keitimas

Pažymėkite paveikslėlius ir pasirinkite `Įrankiai > Papildiniai > Nuotraukos (EXIF) > Pakeisti paveikslėlius...`:

| Pasirinkimas | Ką jis daro |
|---|---|
| *Atsukti stačiai* | Pasuka kiekvieną paveikslėlį taip, kaip fotoaparatas užrašė, kad buvo laikomas, todėl jis visur rodomas teisingai |
| *Sumažinti* | Sumažina paveikslėlį, kurio ilgiausia kraštinė didesnė už nurodytą pikselių skaičių; mažesnis paliekamas, koks yra |
| *Pašalinti metaduomenis* | Praleidžia EXIF (fotoaparatą, nustatymus, fotografavimo vietą) ir spalvų profilį. Tai darykite prieš dalindamiesi paveikslėliais |
| *Išlaikyti failų laikus* | Nauji failai išlaiko originalų keitimo laikus |
| *Failo formatas* | Išsaugo kaip JPEG, PNG, WebP arba TIFF, arba kiekvieną jo paties formatu |
| *Kokybė* | JPEG ir WebP: 95 vos atskiriama nuo originalo, mažesnė reiškia mažesnį failą |
| *Įrašyti* | Ant originalų arba kaip naujus failus, kurių vardams pridėta priesaga (`photo_edited.jpg`) |

Kiekvieną kartą iš naujo išsaugant JPEG prarandama šiek tiek kokybės, kad ir kas būtų pasirinkta. Konvertuojant į kitą
formatą rašomas naujas failas (`photo.png`), o originalas paliekamas. Kiekvienas paveikslėlis įrašomas visas arba
visai neįrašomas: nepavykęs išvardijamas pabaigoje, o kiti atliekami.
