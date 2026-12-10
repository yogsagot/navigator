# Katselin

`F3` näyttää kohdistimen alla olevan tiedoston muuttamatta sitä. Katselin avautuu heti tiedoston koosta riippumatta.

![Katselin Python-tiedostossa: teksti väritettynä ja paikka tiedostossa alareunan kehyksessä](shots/viewer.svg)

## Näppäimet

| Näppäin | Toiminto |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Vieritä |
| `F2` | Rivitä pitkät rivit tai lopeta rivitys |
| `F4` | Vaihda tekstin, heksan ja vedoksen välillä |
| `F5` | Siirry osoitteeseen |
| `F6` | Vaihda merkkisuodatinta |
| `F7` | Etsi; `Shift+F7` etsii uudelleen, `Ctrl+F7` taaksepäin |
| `Shift+F3` | Näytä Markdown-, HTML- tai vastaava tiedosto renderöitynä tai lähdekoodina |
| `Shift+F4` | Muokkaa tiedostoa |
| `Shift+F5` | Tallenna tiedosto toisella nimellä |
| `Shift+F6` | Valitse merkistö, jolla teksti luetaan |
| `Ctrl+T` | Seuraa kasvavan tiedoston loppua |
| `Ctrl+G` | Näytä vain tekstiä vastaavat rivit |
| `Alt+PgDn` | Luettele aiemmin katsellut tiedostot |
| `Esc`, `F3` | Sulje katselin |

![Sama tiedosto heksatilassa: siirtymä, tavut ja niitä vastaavat merkit](shots/viewer-hex.svg)

Samat komennot ovat *Katsele*-valikossa, joka on valikkorivillä katselimen ollessa auki.

Heksatilassa tavuja voi muuttaa: kirjoita heksanumeroita niiden päälle tai paina `Tab` ja kirjoita merkkejä.
`Shift+F2` kirjoittaa muutokset tiedostoon.

## Tiedoston avaaminen

| Näppäin tai valikon kohta | Toiminto |
|---|---|
| `F3`, *Tiedosto > Katsele > Sellaisenaan* | Näyttää kohdistimen alla olevan tiedoston tavalla, joka sopii sen lajille parhaiten (alla) |
| `Alt+F3`, *Tiedosto > Katsele > Vaihtoehtoinen katselu* | Näyttää sen Navigatorin katselimessa, ei koskaan taulukkona, arkistona tai `viewers.ini`-tiedoston ohjelmalla |
| *Tiedosto > Katsele > Tekstinä*, *Hex-muodossa* | Avaa katselimen tekstitilassa tai heksatilassa |
| *Tiedosto > Katsele > Tietokantana* | Avaa dBase- tai SQLite-tiedoston [taulukkona](#taulukot) nimestä riippumatta |
| *Tiedosto > Katsele > Laskentataulukkona* | Avaa CSV- tai TSV-tiedoston taulukkona |
| *Tiedosto > Katsele > Avaa* | Näyttää valitsemasi tiedoston [tiedostoikkunassa](dialogs.md#tiedoston-valinta) ilman tiedostonhallintaa |
| `Alt+PgDn` | Näyttää tiedoston aiemmin katseltujen tiedostojen luettelosta |

`F3` avaa dBase-, SQLite- tai CSV-tiedoston taulukkona ja menee arkiston sisään, kuten `Enter`. Muuten, jos
`viewers.ini` nimeää tiedostolle ohjelman, se ohjelma näyttää tiedoston ([tiedostoliitokset](user-menu.md#tiedostoliitokset));
muussa tapauksessa katselee Navigatorin katselin. Jos asetusten [Järjestelmä](settings.md#järjestelmä)-sivulla
kohta *Sisäinen katselin* ei ole valittu, `F3` suorittaa `viewers.ini`-tiedoston ohjelman tai muuten `$PAGER`-ohjelman.

`F3` hakemistossa laskee kaiken sen sisällön koon.

## Mitä näytetään erityisellä tavalla

Jotkin tiedostot näytetään muuna kuin tekstinään. `Shift+F3` tai *Katsele > Merkintänäkymä* vaihtaa sen ja
tiedoston oman tekstin välillä; alareunan kehyksessä oleva merkki, kuten `{Markdown}`, on yliviivattu, kun
näet tekstin, ja sen napsautus vaihtaa myös.

![Markdown-tiedosto sivuna: alleviivattu otsikko, kappale, luettelo luettelomerkein ja taulukko sekä {Markdown} alareunan kehyksessä](shots/markup-view.svg)

- **Markdown ja HTML** näytetään sivuna: otsikot, luettelot, taulukot, lainaukset ja
  koodilohkot asetellaan, ja kappaleet rivitetään ikkunan leveyteen. Pääte voi avata sivulla olevan linkin.
  Haku `F7`:llä etsii tiedoston omasta tekstistä ja näyttää paikan sivulla.
- [Laajennuksen](plugins.md) *documents* avulla myös **reStructuredText-, EPUB-, Word- ja OpenDocument-tiedostot** näytetään sivuna
  ja **PDF** tekstinä sivu kerrallaan: sen kuvat jätetään pois, eikä `F7` löydä PDF:n tekstiä, koska se on pakattu
  tiedoston sisään.
- **ANSI-taide** (`.ans`) piirretään omin värein, niin kuin DOS-näyttö tai BBS sen piirsi: koodisivun 437 lohkot ja
  viivat, kuusitoista VGA-väriä ja kohdistimen siirrot. `Shift+F3` näyttää sen sijaan ohjauskoodit.
- **Kuva** piirretään kuvana päätteessä, joka osaa piirtää sen, kittyn grafiikkaprotokollan tai
  sixelin avulla. Useimmat kuvatyypit tarvitsevat Python-paketin Pillow (`pip install navigator-fm[images]`);
  ilman sitä piirretään vain PNG kittyssä. Muualla näytetään kuvan tavut. `--graphics`
  [komentorivillä](command-line.md#värit-ja-merkit) kertoo, mitä pääte osaa, kun sen kysyminen epäonnistuu.
- **JSON, YAML, TOML, XML ja property list -tiedostot** avautuvat tekstinä, ja `Shift+F3` näyttää ne
  [datapuuna](#datapuu).
- **dBase-, SQLite- ja CSV-tiedostot** avautuvat tietueiden [taulukkona](#taulukot) omaan ikkunaansa.

Yli 4 Mt:n tiedosto tai yli 64 Mt:n kuva näytetään tekstinä. [Katselutyypit](settings.md#katselutyypit)-asetukset
kertovat, mitkä lajit näytetään erityisellä tavalla ja millä tiedostomaskeilla.

## Pikakatselu

`Ctrl+Q` näyttää kohdistimen alla olevan tiedoston toisen paneelin paikalla ja seuraa kohdistinta sen liikkuessa. `Tab`
siirtää näppäimistön näkymään, jossa katselimen näppäimet toimivat.

![Pikakatselu oikean paneelin paikalla: vasemman paneelin kohdistimen alla olevan LICENSE-tiedoston teksti](shots/quick-view.svg)

## Hakeminen

`F7` etsii tiedostosta. `Shift+F7` etsii uudelleen ja `Ctrl+F7` taaksepäin.

![Katselimen hakuikkuna: teksti, sama teksti heksatavuina, valinnat ja suunta](shots/viewer-find.svg)

- *Etsi* on haettava teksti. *Heksa* on sama haku kirjoitettuna tavuina heksanumeroin; kirjoita siihen
  riviin, joka sopii haettavaan paremmin.
- *Kirjainkoko* erottaa isot kirjaimet pienistä.
- *Kokonaiset sanat* ohittaa tekstin, kun se on osa pidempää sanaa.
- *Suunta*: *Eteenpäin* kohti tiedoston loppua tai *Taaksepäin* kohti sen alkua.

Suuren tiedoston haku näyttää edistymisensä, ja *Pysäytä*, `Esc` tai `Enter` lopettaa sen.

## Siirtyminen osoitteeseen

`F5` heksatilassa kysyy *Osoite*-arvoa, tiedoston sijaintia heksana kirjoitettuna, ja näyttää tiedoston siitä alkaen.

## Rivien suodatus

`Ctrl+G` tai *Katsele > Suodata rivit* näyttää vain ne rivit, jotka sisältävät tekstin.

![Suodata rivit -ikkuna: teksti error sekä valinnat Säännöllinen lauseke, Kirjainkoko ja Käännä](shots/filter-lines.svg)

- *Säännöllinen lauseke* käsittelee tekstin säännöllisenä lausekkeena.
- *Kirjainkoko* erottaa isot kirjaimet pienistä.
- *Käännä (täsmäämättömät rivit)* näyttää rivit, jotka eivät sisällä sitä.

## Datapuu

`Shift+F3` JSON-, YAML-, TOML-, XML- tai property list -tiedostossa näyttää sen datan puuna, ja `Shift+F3` uudelleen palaa
tekstiin. Alimmalla rivillä on kohdistimen alla olevan solmun polku.

![JSON-tiedoston datapuu: sen avaimet ja arvot, panels- ja servers-haarat auki sekä .panels, kohdistimen alla olevan solmun polku, alareunassa](shots/data-tree.svg)

| Näppäin | Toiminto |
|---|---|
| `F7` | Etsi avaimista ja arvoista; `Shift+F7` etsii uudelleen |
| `Ctrl+S` | Etsi avain sitä kirjoittaessa |
| `Ctrl+Ins` | Kopioi solmun polku leikepöydälle |
| `Ctrl+Shift+C` | Kopioi solmun arvo leikepöydälle |
| `Shift+F4` | Muokkaa tiedostoa |
| `Esc` | Sulje ikkuna |

*Data*-valikossa on samat komennot sekä *Laajenna kaikki*.

## Taulukosta hakeminen

`F7` taulukossa etsii tietueista tekstiä. `Shift+F7` toistaa haun.

- *Haettava teksti* on etsittävä teksti.
- *Kirjainkoko* erottaa isot kirjaimet pienistä.
- *Alue*: *Kohdistimen kentässä* etsii vain sarakkeesta, jossa kohdistin on, *Kaikissa kentissä* jokaisesta sarakkeesta.
- *Suunta*: *Eteenpäin* kohdistimesta kohti viimeistä tietuetta, *Taaksepäin* kohti ensimmäistä tai *Koko alue*
  ensimmäisestä tietueesta alkaen.

## Taulukot

dBase-, SQLite- tai CSV-tiedosto avautuu tietueiden taulukkona.

![CSV-tiedosto taulukkona: viiden sarakkeen otsikkorivi ja kahdeksan tietuetta sekä 1/8 alareunan kehyksessä](shots/table-view.svg)

- `F2` näyttää taulukon rakenteen: sen kentät ja niiden tyypit.
- `F3` muistiokentässä näyttää muistion tekstin ikkunassa, jossa katselimen näppäimet toimivat.
- `F6` SQLite-tiedostossa kysyy kyselyä. Vain lukeva kysely suoritetaan; tiedostoa ei koskaan muuteta.
- `Shift+F6` CSV- tai TSV-tiedostossa määrittää, miten se jaetaan soluihin: *Erotin* (*Pilkku*, *Puolipiste*, *Tab*,
  *Pystyviiva* tai *Muut*, jolloin merkki kirjoitetaan viereen), onko *Ensimmäinen rivi on otsikko*, ja
  *Merkistö*.
