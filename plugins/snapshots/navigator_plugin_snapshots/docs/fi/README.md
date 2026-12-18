# Tilannevedokset

Tilannevedosten laajennus näyttää hakemiston tai tiedoston aiempia versioita niistä tilannevedoksista, joita tiedostojärjestelmäsi jo säilyttää:

| Laji | Mistä ne tulevat |
|---|---|
| snapper | snapperin tekemät Btrfs-tilannevedokset (openSUSE, Fedora ja muut) päivämäärineen ja kuvauksineen |
| Timeshift | Timeshiftin tilannevedokset sekä Btrfs- että rsync-tilassa (myös toisella levyllä) |
| ZFS | ZFS-tietojoukon (dataset) tilannevedokset |
| `.snapshot` | Tilannevedokset, joita NetApp tai muu tiedostopalvelin tarjoaa NFS:n tai SMB:n kautta |

Mitään ei muuteta: tilannevedoksia vain luetaan, ja minkä tahansa palauttaminen on tavallinen kopiointi.

## Aiemmat versiot

`Levy > Laajennukset > Aiemmat versiot...` luettelee tilannevedokset, joissa aktiivisen paneelin hakemisto on, uusimmat ensin, päivämäärän, lajin, nimen ja kuvauksen kera. Ennen hakemiston syntyä otetun tilannevedoksen kohdalla lukee *(ei silloin olemassa)*. Valitse yksi: aktiivinen paneeli siirtyy hakemistoon sellaisena kuin se oli siinä tilannevedoksessa ja toinen paneeli hakemistoon sellaisena kuin se on nyt. Palauta tiedosto kopioimalla se toiselle puolelle `F5`:llä.

Kun paneeli on jo tilannevedoksen sisällä, luettelo alkaa kohdalla *Nykyinen versio*, joka vie paneelin takaisin hakemistoon sellaisena kuin se on nyt.

## Vertaa tilannevedokseen

`Levy > Laajennukset > Vertaa tilannevedokseen...` kysyy tilannevedosta samalla tavalla, asettaa paneelit vierekkäin ja avaa ikkunan *Synkronointi*: jokainen tiedosto, joka eroaa tilannevedoksen ja nykytilan välillä, kummankin puun koko syvyydeltä. Ikkunan `F5` kopioi valitun puolen toiselle puolelle, kuten toiminnossa `Hakemistojen vertailu`.

## Tiedoston versiot

*Tämän tiedoston versiot* tiedoston hiiren oikean painikkeen valikossa (kohdassa *Laajennukset*) luettelee tiedoston kopion jokaisesta tilannevedoksesta, jossa sellainen on, uusimmat ensin. Kokojen ja päivämäärien perusteella näkee, mitkä eroavat. `F3` näyttää yhden, `F5` kopioi sen takaisin ja `..` palaa hakemistoon.

## Kun mitään ei löydy

- Hakemisto on tiedostojärjestelmässä, jossa ei ole tilannevedoksia (ext4, XFS ilman LVM-tilannevedoksia): näytettävää ei ole.
- Tilannevedokset kuuluvat rootille. openSUSEssa `/.snapshots` on vain rootin luettavissa, ja laajennus kertoo sen sen sijaan, että se ei löytäisi mitään. Nähdäksesi ne aja Navigator rootina tai salli käyttäjällesi tilannevedosten lukeminen.
- ZFS-tilannevedokset luetellaan nimen perusteella katsomatta niiden sisään, joten ennen hakemiston syntyä otettu tilannevedos paljastuu vasta, kun avaat sen.
