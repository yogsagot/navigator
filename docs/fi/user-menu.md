# Käyttäjävalikko ja tiedostoliitokset

## Käyttäjävalikko

`F2` avaa omien komentojesi valikon. Navigator etsii tiedostoa nimeltä `.navigator-menu.ini` paneelin
hakemistosta ja jokaisesta sen yläpuolisesta hakemistosta; se on *paikallinen* valikko. Kun sellaista ei ole, se käyttää *yleistä* valikkoa,
`menu.ini`-tiedostoa Navigatorin asetushakemistossa.

![Navigatorin mukana tuleva käyttäjävalikko: neljä komentoa ja viisi alivalikkoa](shots/user-menu.svg)

Valikossa `F2` vaihtaa paikallisen ja yleisen valikon välillä, ja `F4` avaa näkyvissä olevan muokkaimessa.
*Valinnat > Yleisen valikon määritys* ja *Paikallisen valikon määritys* muokkaavat niitä myös.

### Valikon kirjoittaminen

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` on kohta. Sen alla olevat sisennetyt rivit ovat saman kohdan lisäkomentoja.
- `[Name]` aloittaa alivalikon ja `[Name/Inner]` sen sisällä olevan.
- Rivi, jolla on vain `-`, on erotin.
- `~` kirjaimen edessä tekee siitä kohdan pikanäppäimen. Otsikko, joka alkaa `F1`...`F12` ja välilyönnillä, valitaan
  kyseisellä näppäimellä.

Nämä tarkoittavat aktiivisen paneelin kohdistimen alla olevaa tiedostoa:

| Kirjoitat | Siitä tulee |
|---|---|
| `!` | Nimi ilman tarkennetta |
| `.!` | Tarkenne pisteineen |
| `!.!` | Koko nimi |
| `!\` | Hakemisto, joka päättyy `/`-merkkiin |
| `!/` | Hakemisto ilman loppu-`/`-merkkiä |
| `!!` | `!` |

Samat `$`-merkillä `!`:n sijaan tarkoittavat toisen paneelin tiedostoa, joten kirjoita `$$` omaa `$`-merkkiäsi varten. `%1` on tiedosto, joka luettelee
aktiivisen paneelin merkityt nimet, ja `%2` toisen paneelin merkityt nimet.

`%3`...`%9` ovat sanoja, joita kysytään kohdan suorituksen aikana. Rivi `<Title` antaa kysymykselle otsikon, ja
`<=text` täyttää vastauksen lähtökohdaksi.

Nimet lainataan komentotulkille tarvittaessa, joten älä pane niiden ympärille lainausmerkkejä. Komennot suoritetaan
konsolin komentotulkissa, aivan kuin olisit kirjoittanut ne.

## Tiedostoliitokset

Viisi muuta asetushakemiston tiedostoa kertoo, miten kutakin tiedostolajia käsitellään. Jokaisessa on osio kutakin
tiedostomaskia kohti.

| Tiedosto | Mitä se päättää | Muokataan kohdasta |
|---|---|---|
| `extensions.ini` | Mitä `Enter` suorittaa tiedostolle | *Valinnat > Muokkaa tarkennetiedostoa* |
| `viewers.ini` | Mitä `F3` suorittaa katselimen sijaan | *Valinnat > Katselimet* |
| `editors.ini` | Mitä `F4` suorittaa muokkaimen sijaan | *Valinnat > Muokkaimet* |
| `quickrun.ini` | Mitä `Ctrl+Shift+F1`...`Ctrl+Shift+F10` suorittavat | *Valinnat > Muokkaa Quick run -tiedostoa* |
| `highlight.ini` | Miten muokkain ja katselin värittävät tiedoston, ja muokkaimen asetukset sille | *Valinnat > Muokkaa korostustiedostoa* |

`Alt+F3` käyttää aina Navigatorin omaa katselinta. `Alt+F4` käyttää `editors.ini`-tiedoston ohjelmaa, kun `F4` käyttää Navigatorin
muokkainta, ja päinvastoin; katso [muokkain](editor.md#tiedoston-avaaminen). Jokainen tiedosto kirjoitetaan esimerkkeineen
Navigatorin ensimmäisellä käynnistyskerralla. `highlight.ini` kuvataan kohdassa [Syntaksin
korostus](editor.md#syntaksin-korostus).
