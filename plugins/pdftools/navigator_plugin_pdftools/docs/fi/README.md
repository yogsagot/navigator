# PDF-työkalut

PDF-työkalut käsittelevät paneelissa valittuja PDF-tiedostoja: merkittyjä tai kohdistimen alla olevaa. Ne löytyvät valikosta `Työkalut > Laajennukset > PDF-työkalut`; *Kierrä sivuja* ja *Poimi sivuja* ovat myös PDF:n hiiren oikean painikkeen valikossa (kohdassa *Laajennukset*).

Jokainen uusi tiedosto tulee alkuperäisen viereen samaan hakemistoon, eikä olemassa olevaa tiedostoa koskaan korvata: varattu nimi saa numeron, kuten `merged (2).pdf`. Ainoa poikkeus on *Kierrä sivuja* yhdessä valinnan *Korvaa alkuperäinen* kanssa. Tiedosto kirjoitetaan kokonaan tai ei lainkaan, ja pitkä toiminto näyttää edistymisensä ja sen voi keskeyttää.

## Yhdistä

`Yhdistä...` asettaa valittujen PDF:ien (kahden tai useamman) sivut peräkkäin uuteen tiedostoon. Ikkuna luettelee ne siinä järjestyksessä, jossa niiden sivut seuraavat toisiaan: siirrä yhtä painikkeilla *Ylös* ja *Alas*, ja anna uudelle tiedostolle nimi (aluksi `merged.pdf`).

## Jaa sivuiksi

Jokaisen valitun PDF:n jokaisesta sivusta tulee oma tiedostonsa: `report.pdf` antaa tiedostot `report-001.pdf`, `report-002.pdf` ja niin edelleen.

## Poimi sivuja

Kysyy, mitkä sivut, ja kirjoittaa ne annetussa järjestyksessä uuteen tiedostoon, joka nimetään niiden mukaan: `report-p1-3,5.pdf`. Sivut kirjoitetaan kuten tulostusikkunassa: `1-3, 5, 8-` tarkoittaa sivuja 1–3, sivua 5 ja sivusta 8 loppuun; `3,1` sijoittaa sivun 3 ennen sivua 1.

## Kierrä sivuja

Kysyy, mitkä sivut (aluksi kaikki) ja mihin suuntaan: 90 astetta myötäpäivään, 180 astetta tai 90 astetta vastapäivään. Tulos menee tiedostoon `report-rotated.pdf` tai, valinnalla *Korvaa alkuperäinen*, itse tiedoston päälle.

## Salaa ja pura salaus

`Salaa...` kysyy salasanan kahdesti ja kirjoittaa tiedoston `report-encrypted.pdf`, joka kysyy tätä salasanaa avattaessa. Se käyttää AES-256:ta, kun Python-paketti `cryptography` on asennettu; ilman sitä käytetään heikompaa RC4:ää, ja siitä kerrotaan sinulle.

`Pura salaus...` kysyy valittujen salattujen PDF:ien salasanan ja kirjoittaa tiedoston `report-decrypted.pdf` ilman salasanaa.

Salasanaa vaativaa PDF:ää ei voi yhdistää, jakaa, kiertää eikä siitä voi poimia sivuja: pura sen salaus ensin.
