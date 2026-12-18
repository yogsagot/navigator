# Holvit

Holvien laajennus avaa salattuja holveja paneeliin: annat salasanan, ja paneeli näyttää holvin tiedostot salaamattomina, niin että voit käsitellä niitä kuin missä tahansa hakemistossa. Holvin lukitseminen sulkee sen taas.

| Laji | Mikä holvi on | Tarvitsee |
|---|---|---|
| gocryptfs | Hakemisto, jossa on `gocryptfs.conf` | `gocryptfs` ja FUSE |
| CryFS | Hakemisto, jossa on `cryfs.config` | `cryfs` ja FUSE |
| VeraCrypt | Taltiotiedosto, `.hc` (tai TrueCryptin `.tc`) | `veracrypt` sekä oikeuden liittää (se pyytää sitä sudon kautta) |

Laji, jonka ohjelmaa ei ole asennettu, kertoo, mitä pitää asentaa.

## Avaaminen

- `Enter` holvin tiedoston `gocryptfs.conf` tai `cryfs.config` kohdalla tai VeraCrypt-taltion kohdalla.
- `Levy > Laajennukset > Salatut holvit > Avaa holvi...`: kohdistimen kohdalla oleva holvi tai holvihakemisto, jossa paneeli on.
- *Avaa holvi...* holvin hiiren oikean painikkeen valikossa (kohdassa *Laajennukset*).

Salasana kysytään valintaikkunassa (uudelleen, jos se oli väärä) ja annetaan työkalulle yksityisesti: se ei koskaan näy komentorivillä, jonka muut käyttäjät voisivat nähdä. Holvi avataan Navigatorin yksityiseen hakemistoon, ja paneeli siirtyy sinne. Avoimet holvit näkyvät `Alt+F1`/`Alt+F2`-luettelossa.

## Lukitseminen

`Levy > Laajennukset > Salatut holvit > Lukitse holvi` lukitsee holvin, jossa paneeli on (tai kysyy, minkä, kun useampi on auki), ja *Lukitse kaikki* lukitsee ne kaikki. Jokainen holvin sisällä oleva paneeli palaa ensin hakemistoon, jossa holvi on, jottei mikään pidä sitä auki; hetken vielä varattuna olevaa holvia yritetään uudelleen.

Kun Navigator suljetaan, sen avaamat holvit lukitaan. Holvi, joka jäi auki istunnosta, joka ei päättynyt normaalisti, siivotaan seuraavassa käynnistyksessä.

## Asetukset

Tiedostossa `navigator.ini`, osiossa `[plugin_vaults]`:

| Asetus | Mitä se tekee |
|---|---|
| `enter_opens_vault` | `Enter` holvin asetustiedoston tai taltion kohdalla avaa holvin (aluksi päällä); pois päältä `Enter` avaa sen kuten minkä tahansa tiedoston |
| `lock_on_exit` | Lukitsee avoimet holvit, kun Navigator suljetaan (aluksi päällä) |
