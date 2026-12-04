# Arkistot

Navigator näyttää arkiston hakemistona: `Enter` zip- tai tar-tiedostolla menee sen sisään, ja sen tiedostoja voi
katsella ja kopioida ulos kuten mitä tahansa muita. Tämä sivu käsittelee arkistojen avaamista, luomista ja purkamista.

## Arkiston avaaminen

![Zip-tiedosto avattuna paneelissa yksityiskohtaisessa näkymässä: sen hakemistot ja tiedostot kokoineen, pakattuine kokoineen, pakkaussuhteineen ja päiväyksineen sekä kohdistimen alla olevan tiedoston pakattu koko ja pakkaussuhde](shots/open-archive.svg)

`Enter` tai `Ctrl+PgDn` arkistolla menee sen sisään; `..` sen ylimmällä tasolla tuo takaisin ulos. `Enter` tunnistaa
arkiston nimestä: `.zip`, `.tar.gz`, `.7z`, `.deb` ja vastaavat. *Tiedosto > Arkisto > Avaa arkisto* tai `Ctrl+PgDn`
avaa kohdistimen alla olevan tiedoston arkistona nimestä riippumatta, minkä avulla voi katsoa staattisen kirjaston
(`.a`) tai AppImagen sisään, jonka `Enter` suorittaisi. Kun *ENTER avaa arkiston* ei ole ruksattuna asetusten sivulla
[Tiedostopaneelit](settings.md#tiedostopaneelit), vain `Ctrl+PgDn` avaa.

Sisällä `F5` kopioi tiedostoja ulos. Jos muoto on muutettavissa, `F8` poistaa tiedostoja ja tiedostoja voi myös
kopioida sisään. Yksityiskohtainen näkymä näyttää jokaisen tiedoston pakatun koon ja sen, kuinka paljon se pakkautui.

| Muoto | Mitä se vaatii | Muutettavissa |
|---|---|---|
| ZIP, TAR sekä gzipillä, bzip2:lla tai xz:lla pakattu TAR | Ei mitään | Kyllä |
| Yksittäinen gzipillä, bzip2:lla, xz:lla tai lzma:lla pakattu tiedosto | Ei mitään | Vain se yksi tiedosto |
| TAR tai yksittäinen zstd:llä pakattu tiedosto | Ohjelma `zstd`, ennen Python 3.14:ää | Kyllä; yksittäinen tiedosto vain se tiedosto |
| 7Z | 7-Zip (`7z`, `7zz` tai `7za`) | Kyllä |
| RAR | `unrar` tai 7-Zipin `7z` tai `7zz` | Vain RARLABin `rar`:lla |
| Debian- ja RPM-paketit, CPIO, staattiset kirjastot (`.a`) | Ei mitään | Ei |
| SquashFS-levykuvat ja AppImaget | `unsquashfs`, squashfs-tools-paketista | Ei |

Kun ohjelma puuttuu, `Enter` kertoo, mikä pitää asentaa, sen sijaan että suorittaisi tiedoston. Salasanalla suojattu
arkisto kysyy salasanaa.

## Arkiston testaus

*Tiedosto > Arkisto > Testaa arkisto* arkiston sisällä lukee valitut tiedostot läpi ja tarkistaa jokaisen, tai
koko arkiston, kun kohdistin on kohdassa `..` eikä mitään ole merkitty. Tiedosto, joka ei läpäise tarkistusta,
nimetään. *Vain testaus* [Pura](#tiedostojen-purkaminen)-ikkunassa tekee saman ulkopuolelta.

## Arkiston luonti

`Shift+F1` tai *Tiedosto > Arkisto > Luo arkisto* pakkaa valinnan uuteen arkistoon.

![Luo arkisto -ikkuna: arkiston nimi, tyyppi, pakkaus ja kolme valintaa](shots/create-archive.svg)

- *Arkistoi* on arkiston nimi. Rivi avautuu toisen paneelin hakemistoon; nimi ilman hakemistoa luo arkiston
  nykyiseen hakemistoon. *Puu* valitsee hakemiston puusta. Jos arkisto on jo olemassa, sinulta kysytään, lisätäänkö
  siihen vai korvataanko se.
- *Arkistotyyppi* valitsee muodon. Nimen pääte seuraa tyyppiä, ja päätteen kirjoittaminen valitsee tyypin. Tyyppi,
  joka tarvitsee asentamattoman ohjelman, näkyy harmaana, ja painikkeiden yläpuolella oleva rivi kertoo, minkä.
- *Pakkaus* vaihtaa aikaa kokoon, arvosta *Ei mitään* arvoon *Ultra*. Tasot, joita muoto ei tunne, ovat harmaina;
  tavallisessa TARissa niitä ei ole.
- *Salasana* salaa arkiston. Se on käytettävissä ZIPille ja 7Z:lle, kun 7-Zip on asennettu, sekä RARille. Salasana
  pyydetään kirjoittamaan toiseen kertaan.

Valinnat:

- *Tallenna polut* säilyttää jokaisen tiedoston hakemistot arkiston sisällä, ei pelkkää nimeä.
- *Siirrä tiedostot* poistaa tiedostot, kun ne ovat arkistossa.
- *Seuraa linkkejä* pakkaa sen, mihin linkki osoittaa, ei itse linkkiä.

## Tiedostojen purkaminen

![Pura tiedostot -ikkuna: minne puretaan, Pura polkuineen ruksattuna, Vain testaus sekä painikkeet OK, Peruuta, Puu ja Ohje](shots/extract.svg)

`Shift+F2` arkistolla tai *Tiedosto > Arkisto > Pura arkisto* purkaa sen nimeämääsi hakemistoon. Arkiston sisällä
*Pura kohteeseen* purkaa valinnan.

- *Pura polkuineen* luo arkiston hakemistot. Ilman sitä jokainen tiedosto menee suoraan kohdehakemistoon.
- *Vain testaus* tarkistaa arkiston virheiden varalta eikä kirjoita mitään.

*Puu* valitsee kohdehakemiston puusta.
