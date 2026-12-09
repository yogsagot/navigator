# Työkalut

## Prosessiluettelo

*Työkalut > Prosessiluettelo* näyttää käynnissä olevat prosessit.

![Prosessiluettelo-ikkuna: kahdeksan prosessia käyttäjineen, tiloineen, suoritinosuuksineen, muisteineen ja komentoineen](shots/process-list.svg)

| Näppäin | Toiminto |
|---|---|
| Kirjoittaminen, `F4` | Suodata luettelo prosesseihin, joiden komento, nimi, käyttäjä tai numero sisältää tekstin; `Esc` tyhjentää sen |
| `Ctrl+T` | Näytä prosessit vanhempien ja lasten puuna |
| `Ctrl+H` | Näytä vain omat prosessit |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Järjestä numeron, käyttäjän, tilan, suoritinkuorman, muistin tai komennon mukaan |
| `Left`, `Right` | Vieritä pitkiä komentoja |
| `F3` | Näytä prosessin tiedot |
| `F7` | Lähetä valitsemasi signaali |
| `F8`, `Del` | Lopeta prosessi kysyttyäsi |
| `Ctrl+R` | Lue luettelo uudelleen |

Sarakkeen otsikon napsautus järjestää luettelon sen mukaan. Kun signaali evätään oikeuksien puutteen vuoksi, sinulle tarjotaan
sen lähettämistä rootina.

## Palvelut

*Työkalut > Palvelut* luettelee järjestelmän palvelut ja ohjaa niitä systemd:n, OpenRC:n, runitin tai SysVinitin kautta.

![Palvelut-ikkuna: seitsemän yksikköä tiloineen ja tieto siitä, käynnistyvätkö ne käynnistyksessä](shots/services.svg)

| Näppäin | Toiminto |
|---|---|
| `Enter` | Näytä palvelun tiedot |
| `F3` | Näytä sen loki ja seuraa sitä |
| `F4` | Muokkaa sen asetuksia |
| `F5`, `F6`, `F7` | Käynnistä, käynnistä uudelleen, lataa uudelleen |
| `F8`, `Del` | Pysäytä kysyttyäsi |
| `Ctrl+E`, `Ctrl+D` | Ota käyttöön ja poista käytöstä käynnistyminen käynnistyksessä |
| `Ctrl+U` | Näytä omat palvelusi |
| `Ctrl+A` | Näytä kaikentyyppiset yksiköt |
| `Ctrl+S` | Suodata luettelo |
| `Ctrl+R` | Lue luettelo uudelleen |

Järjestelmäpalvelun muuttaminen vaatii yleensä rootin, jota sinulle tarjotaan.

## Järjestelmänvalvonta

*Työkalut > Järjestelmänvalvonta* näyttää kunkin suorittimen kuorman, käytössä olevan muistin ja swapin sekä
koneen ilmoittamat lämpötilat ja tuulettimien nopeudet.

![Järjestelmänvalvonta-ikkuna: palkki kullekin suorittimelle, muistille ja swapille sekä kaksi lämpötilaa](shots/system-monitor.svg)

## Ympäristön muokkaus

*Työkalut > Muokkaa ympäristöä* näyttää ympäristömuuttujat, jotka annetaan Navigatorista käynnistetyille ohjelmille, ja
antaa muuttaa niitä.

![Ympäristömuuttujien muokkain: muuttujat luettelossa ja kohdistimen alla olevan arvo](shots/environment.svg)

- *Muuttujat* luettelee nimet. Kohdistimen alla olevan arvo on *Arvo*-rivillä, jolla voit muokata
  sitä.
- *Nimeä uudelleen* antaa muuttujalle toisen nimen.
- *Lisää* lisää uuden muuttujan.
- *Poista* poistaa kohdistimen alla olevan muuttujan.
- *OK* säilyttää muutokset; *Peruuta* hylkää ne kaikki.

Muutokset vaikuttavat ohjelmiin, jotka Navigator käynnistää tästä lähtien: ulkoiseen katselimeen ja muokkaimeen, käyttäjävalikon
komentoihin ja konsolin komentotulkkiin. Ne säilyvät, kunnes poistut Navigatorista.

## Järjestelmätiedot

*Työkalut > Järjestelmätiedot* näyttää, mikä kone on: *Emolevy* ja suoritin, *Levyasemat*,
*Muisti* ja kohdassa *Muut* järjestelmä, sen ydin, isännän nimi ja kuinka kauan se on ollut käynnissä.

![Järjestelmätiedot-ikkuna: emolevy, levyt, muisti ja järjestelmä](shots/system-information.svg)

## Kalenteri

*Työkalut > Kalenteri* näyttää kuukauden, jossa tämä päivä on merkitty. Viikkojen alla kohdistimen alla oleva päivä kirjoitetaan auki
[Maa](settings.md#maa)-asetusten päivämäärämuodossa.

![Kalenteri-ikkuna, jossa tammikuu 2026](shots/calendar.svg)

| Näppäin | Toiminto |
|---|---|
| Nuolet | Siirry päivästä toiseen |
| `PgUp`, `PgDn` | Edellinen ja seuraava kuukausi |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Edellinen ja seuraava vuosi |
| `M`, `Y` | Valitse kuukausi tai vuosi luettelosta |
| `T` | Siirry tähän päivään; myös painike *Siirry tähän päivään* |
| `C` | Vaihda toisen kalenterin ja gregoriaanisen välillä |
| `Esc` | Sulje kalenteri |

*Kalenteri*-valikossa on samat komennot ja kaksi lisää. *Kalenterijärjestelmä* näyttää kuukauden toisessa kalenterissa,
kuten heprealaisessa, islamilaisessa tai persialaisessa. *Kalenterinäkymä* kertoo, mitä siitä näytetään gregoriaanisen
kuukauden vieressä: pelkkä sen kuukausi, päivä auki kirjoitettuna sen mukaan gregoriaanisen kuukauden alla, sen kuukausi, jonka alla
gregoriaaninen päivä on kirjoitettu auki, tai molemmat kuukaudet vierekkäin.

## Merkkitaulukko

`Ctrl+B` tai *Työkalut > Merkkitaulukko* etsii merkin ja kirjoittaa sen kohdistimen kohdalle.

![Merkkitaulukko-ikkuna: lohkot vasemmalla, Basic Latinin merkit sekä valitun merkin nimi ja koodit](shots/character-table.svg)

- *Etsi* löytää merkkejä nimen mukaan, kuten `arrow` tai `euro`.
- Vasemmalla oleva luettelo valitsee merkkiryhmän, ja sen alla oleva rivi supistaa ryhmiä nimen mukaan.
- Oikealla oleva ruudukko näyttää ryhmän. Kohdistimen alla oleva merkki kuvataan alareunassa.
- *Lisää* kirjoittaa merkin, ja *Kopioi* panee sen leikepöydälle.

Pelkkään ASCII-merkistöön asetetussa päätteessä taulukko on DOS Navigatorin *ASCII-taulukko*: 256 merkkiä,
joista kohdistimen alla olevan koodi näytetään desimaalina ja heksana.

## SmartPad

`Alt+Q` tai *SmartPad* `≡`-valikossa avaa muistiinpanolehtiön, joka säilyy istunnosta toiseen. Joka kerta kun se
avataan, se lisää loppuun rivin päivämäärällä ja kellonajalla ja asettaa kohdistimen sen alle, joten lehtiö luetaan lokina.
Se on [muokkain](editor.md)-ikkuna, ja se tallentaa itsensä, kun suljet sen.

## Järjestelmävalikko

`≡`-valikossa valikkorivin vasemmassa päässä on se, mikä kuuluu Navigatorille kokonaisuutena.

| Kohta | Toiminto |
|---|---|
| *Tietoja* | Näyttää version, lisenssin ja tekijän |
| *Komentopaletti* | Löytää minkä tahansa [komennon](windows.md#komentopaletti) muutamalla sen kirjaimella |
| *Päivitä näyttö* | Piirtää koko näytön uudelleen toisen ohjelman jättämän sisällön päälle |
| *Näytön lepo* | Käynnistää näytönsäästäjän heti |
| *Näytön kaappaus*, `Shift+Alt+Ins` | Kopioi näytön suorakulmion leikepöydälle |
| *Käyttäjän näyttö*, `Alt+F5` | Näyttää [konsolin](console.md#konsoli), kunnes näppäintä painetaan |
| *Tulosteikkuna*, `Ctrl+O` | Panee ikkunat pois konsoliin kirjoittamista varten ja tuo ne takaisin |
| *SmartPad*, `Alt+Q` | Avaa [muistiinpanolehtiön](#smartpad) |
| *Roskakori päälle/pois* | Näyttää tai piilottaa roskakorin, johon tiedostoja pudotetaan poistettaviksi |
| *Pelit > Tetris ja Pentix*, `Alt+F9` | Avaa [pelin](game.md) |

`Alt+X` poistuu Navigatorista. Se kysyy ensin; *Älä kysy uudelleen* kysymyksessä tai *Lopetuksen vahvistus*
[Vahvistukset](settings.md#vahvistukset)-sivulla kytkee kysymyksen pois.
