# Komentorivi ja konsoli

Paneelien alla on komentorivi ja ikkunoiden takana konsoli: pääte, jossa komentotulkkisi toimii.

## Komentorivi

Kaikki, mitä kirjoitat paneelin ollessa näppäimistön kohteena, menee komentoriville. `Enter` suorittaa sen
komentotulkissa aktiivisen paneelin hakemistossa, ja tuloste näkyy konsolissa.

![Komentorivi, johon on kirjoitettu 'cat s', ja luettelo kahdesta nimestä, jotka sen täydentävät](shots/completion.svg)

| Näppäin | Toiminto |
|---|---|
| `Enter` | Suorita komento |
| `Ctrl+Enter` | Lisää kohdistimen alla olevan tiedoston nimi riville |
| `Ctrl+E`, `Ctrl+X` | Palauta edellinen ja seuraava komento |
| `Tab` | Täydennä kirjoitettavana oleva sana, kun rivillä on tekstiä |
| `Esc` | Tyhjennä rivi |

Kun rivillä on tekstiä, `Left`, `Right`, `Home` ja `End` muokkaavat sitä. `Enter` paneelissa olevan ohjelman kohdalla suorittaa sen.

Komennon jälkeen paneelit lukevat hakemistonsa uudelleen, ja aktiivinen paneeli seuraa komentotulkkia, jos komento
vaihtoi hakemistoa.

## Konsoli

`Ctrl+O` piilottaa ikkunat ja näyttää konsolin; `Ctrl+O` uudelleen tuo ikkunat takaisin. Ikkunoiden ollessa piilossa
näppäimet menevät komentotulkille tai siinä käynnissä olevalle ohjelmalle.

![Konsoli: kaksi komentotulkin kehotteeseen kirjoitettua komentoa, ls -l ja git status --short, tulosteineen sekä komentorivi alareunassa](shots/console.svg)

`Shift+PgUp` ja `Shift+PgDn` vierittävät konsolin aiemmin näyttämää sisältöä, ja `Shift+Up` ja `Shift+Down`
vierittävät rivin kerrallaan.

Kun konsolissa on käynnissä ohjelma, se saa jokaisen näppäimen, myös `F1` ja `F10`; poistu ohjelmasta sen omalla
tavalla ensin.

## Komento ikkunassa

Komento voi toimia omassa ikkunassaan paneelien vieressä konsolin sijaan. Aloita komentorivi
`&`-merkillä tai paina `Shift+Enter` `Enter`-näppäimen sijaan.

![Etäkomentotulkki ikkunassa nimeltä ssh backup@files.example.org: palvelimen tervehdys ja df-komento tulosteineen](shots/command-window.svg)

Ikkunan ohjelma saa jokaisen näppäimen paitsi ne, jotka tuovat toisen ikkunan eteen. Kun ohjelma päättyy, ikkuna
säilyttää tulosteensa ja sen otsikko kertoo, miten se päättyi; `Esc` tai `Enter` sulkee sen. Ikkunan sulkeminen
ohjelman ollessa käynnissä lopettaa ohjelman.

*Työkalut > Etäkomentotulkki* avaa tällaisessa ikkunassa komentotulkin palvelimelle, säiliöön tai laitteeseen.

## Suorita komento

*Tiedosto > Suorita KJ-komento* kysyy komentoa rivillä, joka jakaa komentorivin historian.

- *Ikkunassa* suorittaa sen omassa ikkunassaan, ei konsolissa.
- *Suurennettuna* avaa kyseisen ikkunan koko työpöydän päälle.
- *Modaalisena* pitää näppäimistön siinä ikkunassa, kunnes se suljetaan.

## Komentohistoria

`Alt+F8` tai *Työkalut > Komentohistoria* luettelee kirjoittamasi komennot, uusin viimeisenä.

![Komentohistoria-ikkuna: kuusi komentoa, ensimmäinen säilytettäväksi merkitty, sekä painikkeet Suorita, Lisää, Muokkaa, Poista ja Peruuta](shots/command-history.svg)

- *Suorita* tai `Enter` suorittaa kohdistimen alla olevan komennon.
- *Lisää* panee sen komentoriville suorittamatta.
- *Muokkaa* muuttaa sitä ikkunassa; muutettu komento tulee uusimmaksi.
- *Poista* tai `Del` poistaa sen historiasta.

Luettelossa kirjoittaminen menee sen yläpuolella olevalle *Suodatin*-riville, ja luettelo näyttää vain komennot, jotka sisältävät tekstin, kirjainkoosta riippumatta; `Esc` tyhjentää sen, samoin sen vieressä oleva *X*.

*Työkalut > Sumea historiahaku*, `Alt+Shift+F8`, hakee täällä ja komentotulkissa kirjoitetuista komennoista `fzf`-ohjelmalla.

## Tiedostohistoriat

`Alt+PgDn` luettelee aiemmin katsellut tiedostot ja `Alt+PgUp` aiemmin muokatut tiedostot; ne ovat *Tiedostojen katseluhistoria* ja
*Tiedostojen muokkaushistoria* *Työkalut*-valikossa. *Avaa* avaa kohdistimen alla olevan tiedoston uudelleen, ja *Poista merkintä*
poistaa sen luettelosta.
