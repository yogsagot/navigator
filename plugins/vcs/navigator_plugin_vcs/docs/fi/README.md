# Versionhallinta

Versionhallintalaajennus merkitsee paneeleissa Mercurial-, Subversion- ja Jujutsu-työkopioiden tiedostot samaan tapaan
kuin git-laajennus merkitsee ne gitille. Työkopion hakemistossa jokainen muuttunut kohta saa nimensä perään kirjaimen,
joka näkyy `Valinnat > Värit` -kohdan *VCS*-merkintöjen väreissä:

| Kirjain | Merkitys |
|---|---|
| `M` | Muutettu |
| `A` | Lisätty |
| `D` | Poistettu tai puuttuu levyltä |
| `R` | Nimetty uudelleen tai korvattu |
| `U` | Ristiriidassa |
| `?` | Seuraamaton (Mercurial ja Subversion; Jujutsu seuraa jokaista tiedostoa) |
| `!` | Ohitettu, kun sitä pyydetään asetuksissa |

Hakemisto saa vahvimman kirjaimen siitä, mitä sen alla on muuttunut, joten muutosta voi seurata ylhäältä alaspäin.

Kirjaimet luetaan ajamalla taustalla `hg status`, `svn status` tai `jj diff --summary`, kun paneeli lukee hakemistonsa:
paneeli ei odota niitä, ja ne ilmestyvät hetken kuluttua. Ne luetaan uudelleen aina, kun paneeli luetaan (`Ctrl+R`,
kopioinnin jälkeen, kun tiedosto tallennetaan). Työkopioon ei kirjoiteta mitään eikä palvelimelta kysytä mitään:
Subversionin tila on vain työkopion oma. Jujutsu tallentaa ensin työkopion muutokset, kuten jokainen `jj`-komento tekee.

Kunkin lajin komennon on oltava asennettuna (`hg`, `svn`, `jj`); ilman sitä kyseisen lajin työkopiot eivät yksinkertaisesti
näytä kirjaimia.

## Jujutsu ja git yhdessä

Komennolla `jj git init --colocate` luotu Jujutsu-tietovarasto on myös git-tietovarasto, ja siinä näkyvät git-laajennuksen
kirjaimet. Laajennus jättää tällaisen tietovaraston gitille, ellei *colocated_jj* ole asetettu, jolloin myös Jujutsun
kirjain näytetään, gitin kirjaimen vasemmalla puolella.

## Asetukset

Tiedostossa `navigator.ini`, osiossa `[plugin_vcs]`:

| Asetus | Mitä se tekee |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Kukin laji päällä tai pois (aluksi kaikki päällä) |
| `colocated_jj` | Jujutsun kirjaimet tietovarastossa, joka on myös gitin (aluksi pois päältä) |
| `show_ignored` | Ohitettujen tiedostojen merkitseminen merkillä `!` (aluksi pois päältä: se on hitaampaa suurissa työkopioissa) |
