# Git

Git-laajennus tuo gitin Navigatoriin: kunkin tiedoston tilan ja haaran paneeleihin sekä PyCharmin git-työkalut --
säilön historian haaroineen, ikkunan muutosten valmisteluun ja commitointiin sekä haarojen ikkunan. Se toimii sillä
säilöllä, jossa aktiivinen paneeli on, ja ajaa itse `git`-komentoa, joten se tarvitsee vain asennetun gitin.

| Komento | Näppäin | Mitä se avaa |
|---|---|---|
| `Työkalut > Laajennukset > Git > Loki` | `Ctrl+Shift+G` | [Loki](#loki) |
| `Työkalut > Laajennukset > Git > Commitoi...` | `Alt+Shift+G` | [Commit-ikkuna](#commit-ikkuna) |
| `Työkalut > Laajennukset > Git > Haarat...` | `Ctrl+Shift+B` | [Haarat](#haarat) |

Näppäin, jota jokin toinen laajennus tai omat näppäinsidoksesi jo käyttävät, jätetään vapaaksi;
`Valinnat > Määritykset > Näppäinsidokset` näyttää ikkunoiden näppäimet kohdissa *Git-loki* ja *Git-commit*. Säilön
ulkopuolella komennot ovat harmaina, ja valikko kertoo miksi. Paneelissa tiedoston hiiren oikean painikkeen valikossa
(kohdassa *Laajennukset*) on *Git: tämän tiedoston historia*, joka avaa lokin pelkästään siitä tiedostosta.

## Loki

Haarat ovat vasemmalla: *Kaikki haarat*, uloskuitattu haara (*HEAD*), paikalliset haarat, etähaarat etäsäilöittäin ja
tagit. `Enter` haaran kohdalla näyttää sen historian.

Commitit ovat oikealla, uusin ensin, kukin commit-graafin, siihen osoittavien haarojen ja tagien, aiheen, tekijän,
päiväyksen ja lyhyen tiivisteen kanssa. Kirjoittaminen menee niiden yläpuolella olevalle *Suodatin*-riville, joka
jättää näkyviin ne commitit, joiden aihe, tekijä tai tiiviste sisältää jokaisen kirjoitetun sanan. Loki lukee niin monta
committia kuin `Valinnat > Asetukset > Git` määrää (aluksi 1000).

Committien alla näkyvät kohdistimen alla oleva commit (sen tiiviste, tekijä, päiväys ja koko viesti) ja sen muuttamat
tiedostot. `Enter` tai `F3` tiedoston kohdalla näyttää sen rinnakkain commitia edeltävän version kanssa.

| Näppäin | Mitä se tekee |
|---|---|
| `Tab`, `Shift+Tab` | Siirtyy haarojen, committien ja tiedostojen välillä |
| `Enter` | Haarassa näyttää sen historian; commitissa siirtyy sen tiedostoihin; tiedostossa näyttää sen muutokset |
| `F3` | Kohdistimen alla oleva tiedosto commitia edeltävän version rinnalla |
| `Ctrl+A` | Kaikkien haarojen historia |
| `Ctrl+R` | Lukee säilön uudelleen |
| `Esc` | Sulkee ikkunan |

## Commit-ikkuna

Työpuun muutokset ryhmissä *Ristiriidat*, *Valmistellut*, *Muutokset* ja *Seuraamattomat*, kukin tiedosto sillä
kirjaimella, jonka paneelit sille antavat: `M` muutettu, `A` lisätty, `D` poistettu, `R` nimetty uudelleen,
`?` seuraamaton, `U` ristiriidassa. Tiedosto, joka on muuttunut sekä valmistellussa että sen jälkeen, näkyy kahdesti.

| Näppäin | Mitä se tekee |
|---|---|
| `Space`, `Ins` | Valmistelee kohdistimen alla olevan tiedoston tai peruu valmistelun, jos se on valmisteltu; ryhmän otsikossa koko ryhmän. Ristiriitaisen tiedoston valmistelu merkitsee sen ratkaistuksi |
| `Gray +`, `Gray -` | Valmistelee kaikki muutokset, peruu kaikki valmistelut |
| `Enter`, `F3` | Tiedosto sen toisen version rinnalla: valmisteltu tiedosto HEADin version rinnalla, muut valmistellun rinnalla |
| `F4` | Muokkaa tiedostoa |
| `Ctrl+Enter` | Commitoi |
| `Ctrl+R` | Lukee työpuun uudelleen |

Kirjoita viesti *Viesti*-riville tai koko viesti Navigatorin editorissa painikkeella *Viesti*: tallenna se siellä, niin
ikkuna ottaa sen takaisin. Valitse *Korjaa edellistä*, kun haluat muuttaa viimeisintä committia uuden tekemisen sijaan;
tyhjä viesti täytetään silloin viimeisimmän commitin viestillä. *Commitoi* on harmaana, kunnes jotain on valmisteltu ja
viesti on kirjoitettu. *Peru* peruu kysyttyään kohdistimen alla olevan tiedoston muutokset (tai otsikossa koko ryhmän);
tiedostoihin, joita git ei seuraa, ei kosketa.

Ikkuna lukee työpuun uudelleen aina, kun Navigator tallentaa tiedoston tai saa kopioinnin, siirron tai poiston valmiiksi.

Muut laajennukset voivat lisätä ikkunan *Git*-valikkoon tapoja kirjoittaa viesti: avustajalaajennuksen *Ehdota viestiä
(Avustaja)* kirjoittaa viestin valmistellun perusteella.

## Haarat

Haarojen ikkuna: sen otsikkona on uloskuitattu haara, sitten *Uusi haara*, *Siirry tagiin tai versioon*, paikalliset
haarat ja etähaarat. Haaran valitseminen avaa sille tehtävissä olevat toimet:

- *Siirry* vaihtaa siihen. Etähaara kuitataan ulos uutena paikallisena haarana, joka seuraa sitä.
- *Uusi haara tästä* luo siitä alkavan haaran ja siirtyy siihen.
- *Yhdistä nykyiseen* yhdistää sen uloskuitattuun haaraan. Kun yhdistäminen pysähtyy ristiriitoihin, ikkuna kertoo
  sen: ratkaise ne, valmistele tiedostot Commit-ikkunassa ja commitoi.
- *Nimeä uudelleen* nimeää paikallisen haaran uudelleen.
- *Poista* poistaa paikallisen haaran kysyttyään. Haara, jonka commitit eivät ole millään muulla haaralla, poistetaan
  vasta toisen kysymyksen jälkeen.

Kun git kieltäytyy (esimerkiksi kun uloskuittaus kirjoittaisi työpuun muutosten päälle), näytetään gitin oma viesti.
Jokaisen muutoksen jälkeen paneelit ja laajennuksen avoimet ikkunat lukevat säilön uudelleen.

## Tila paneeleissa

Git-työpuussa jokaisen paneelin luetteleman tiedoston ja hakemiston perässä on kirjain, joka näkyy
`Valinnat > Värit` -kohdan *VCS*-merkintöjen väreissä:

| Kirjain | Merkitys |
|---|---|
| `M` | Muutettu |
| `A` | Lisätty (valmisteltu) |
| `D` | Poistettu |
| `R` | Nimetty uudelleen tai kopioitu |
| `?` | Seuraamaton |
| `!` | Ohitettu |
| `U` | Yhdistämätön: ratkaistava ristiriita |

Hakemisto saa vahvimman kirjaimen siitä, mitä sen alla on muuttunut (`U`, sitten `M`, `D`, `R`, `A`, `?`); ohitettu
tiedosto ei kerro hakemistostaan mitään. Paneelin otsikko nimeää haaran ja kertoo, kuinka paljon se on edellä ja jäljessä
upstreamiaan (`main ↑2↓1`; irrotettu HEAD näyttää commitinsa), ja otsikon työkaluvihje sanoo saman sanoin. Haara väistyy,
ennen kuin polku leikattaisiin liian lyhyeksi luettavaksi.

Git luetaan jokaisen listauksen jälkeen laajennuksen omassa säikeessä, joten hidas `git status` ei koskaan pidätä
paneelia. Kun *Paneelien autopäivitys* on päällä (`Valinnat > Tiedostonhallinta > Asetukset`), Navigatorin ulkopuolella
tehty `git add` tai `git commit` näkyy heti. Vain paikallinen levy luetaan, ei koskaan arkistoa tai *Etsi:*-listausta.

## Asetukset

`Valinnat > Asetukset > Git`:

| Asetus | Mitä se tekee |
|---|---|
| *Kerralla luettavat commitit* | Kuinka monta committia loki lukee |
| *Piirrä commit-graafi* | Graafi aiheiden vieressä |
| *Avaa loki kaikista haaroista* | Loki alkaa kaikkien haarojen historiasta, muuten uloskuitatusta haarasta |
| *Gitin tila* | Kunkin tiedoston kirjain ja haara paneeleissa ([Tila paneeleissa](#tila-paneeleissa)) |
