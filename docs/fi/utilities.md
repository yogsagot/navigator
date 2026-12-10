# Työkalut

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
| *Peli*, `Alt+F9` | Avaa [pelin](game.md) |

`Alt+X` poistuu Navigatorista. Se kysyy ensin; *Älä kysy uudelleen* kysymyksessä tai *Lopetuksen vahvistus*
[Vahvistukset](settings.md#vahvistukset)-sivulla kytkee kysymyksen pois.
