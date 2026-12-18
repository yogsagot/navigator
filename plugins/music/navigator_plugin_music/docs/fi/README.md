# Musiikki

music-laajennus lukee kappaleidesi tunnisteet (MP3, FLAC, Ogg, Opus, M4A ja muut), näyttää ne paneeleissa, nimeää kappaleet niiden mukaan ja muokkaa niitä.

## Paneeleissa

Valintaikkunassa *Sarakkeiden asetukset* (`Alt+K`) on yksityiskohtaista näkymää varten sarakkeet *Esittäjä*, *Albumi*, *Nimi*, *Kappale* (`3/12`) ja *Pituus* (`3:45`), aluksi kaikki pois päältä. `Alt+B` (lajittelujärjestys) sisältää vaihtoehdon *albumin ja kappaleen mukaan*: albumin esittäjän, albumin, levyn ja kappaleen mukaan, siinä järjestyksessä kuin albumi soi.

Kappaleet luetaan vain silloin, kun jokin näistä sarakkeista on näkyvissä tai paneeli on lajiteltu albumin mukaan, joten hakemisto, jossa et niitä käytä, ei maksa mitään.

## Nimeä tunnisteiden mukaan

Merkitse kappaleet ja valitse `Työkalut > Laajennukset > Musiikkitunnisteet > Nimeä tunnisteiden mukaan...` (myös valikossa `Tiedosto > Nimeämistyökalut`). Se avaa joukkonimeämisen ikkunan (`Alt+A`), jossa kunkin kappaleen tunnisteet ovat nimen maskin kenttiä, alkaen maskista `[F:track] - [F:title]`: `track01.mp3` muuttuu nimeksi `01 - Hells Bells.mp3`. Muuta maskia mielesi mukaan:

| Kenttä | Mitä se lisää |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Esittäjä, albumin esittäjä |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albumi, kappaleen nimi, sen tyylilaji |
| `[F:track]`, `[F:disc]` | Kappaleen numero kaksinumeroisena (`03`); levyn numero |
| `[F:year]` | Vuosi |

Tunnisteen `/` (`AC/DC`) muuttuu merkiksi `_`, ja jos kappaleelta puuttuu tunniste, kenttä jää tyhjäksi. Kaikki, mitä ikkuna tekee, on käytettävissä: jokaisen uuden nimen esikatselu, tarkistukset ja `Ctrl+Z`.

## Muokkaa tunnisteita

`Työkalut > Laajennukset > Musiikkitunnisteet > Muokkaa tunnisteita...` tai kappaleen hiiren oikean painikkeen valikon (kohdassa *Laajennukset*) *Musiikki: muokkaa tunnisteita...* näyttää nimen, esittäjän, albumin, albumin esittäjän, vuoden, kappaleen, levyn ja tyylilajin. Kun useita kappaleita on merkitty, kenttä näyttää sen, mikä niillä kaikilla on yhteistä, ja on tyhjä siellä, missä ne eroavat: vain muuttamasi kentät kirjoitetaan, jokaiseen merkittyyn kappaleeseen. Kun tyhjennät kentän, joka kaikilla oli, kyseinen tunniste poistetaan.

Kappaleet kirjoitetaan omassa säikeessään, ja monelle kappaleelle näytetään edistymisikkuna. `Tiedosto > Kumoa` (`Ctrl+Z`) palauttaa vanhat tunnisteet.

Laajennus tarvitsee Python-paketin `mutagen`; ilman sitä komennot ovat harmaina ja kertovat sen.
