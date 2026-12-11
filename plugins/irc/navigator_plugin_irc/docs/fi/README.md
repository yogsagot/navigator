# IRC-asiakas

![IRC-verkon ikkuna: välilehti sen tilalle, jokaiselle kanavalle ja jokaiselle yksityiskeskustelulle, kanavan rivit jäsenineen vieressä ja rivi, jolle kirjoitetaan](shots/irc-channel.svg)

IRC-asiakas puhuu IRC:tä niin kuin mIRC: ikkuna jokaiselle verkolle, ja siinä välilehti verkon tilalle sekä yksi
jokaiselle kanavalle ja jokaiselle yksityiskeskustelulle. Kanavan jäsenet luetellaan sen rivien vieressä, ja
alarivillä kirjoitettu sanotaan näkyvällä välilehdellä tai suoritetaan, jos se on `/command`. *Työkalut >
Laajennukset > IRC-asiakas* sisältää:

| Kohta | Mitä se tekee |
|---|---|
| *Yhdistä...* | Tallennettu verkko tai kirjoitettu palvelin (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) sekä käytettävä nimimerkki |
| *Verkot...* | Tallennetut verkot: niiden palvelimet, nimimerkit, salasanat ja kanavat, joille ne liittyvät |
| *Siirrot* | DCC:llä vastaanotetut ja lähetetyt tiedostot, kuinka pitkällä kukin on tai miten se päättyi |

Jo avattu verkko tuodaan eteen eikä avata uudelleen. Ilman porttia kirjoitettuun palvelimeen otetaan yhteys
TLS:llä porttiin 6697; `+` portin edessä pyytää siihen TLS:ää, ja porteissa 6697 ja 7000 se on aina.

## IRC-ikkuna

Välilehdet ovat ylärivillä: ensin verkon tila, sitten kanavat ja yksityiskeskustelut avaamisjärjestyksessä.
Välilehti, jossa on jotain uutta, merkitään; kanava, jolla asiakas ei enää ole, näytetään hakasulkeissa.
Välilehtien alla oleva rivi on kanavan aihe, tilassa taas palvelin ja sen viive.

| Näppäin | Mitä se tekee |
|---|---|
| `Enter` | Sanoo kirjoitetun tai suorittaa `/command` |
| `Up`, `Down` | Mitä tälle välilehdelle on kirjoitettu aiemmin |
| `Tab` | Täydentää kohdistimen edessä olevan sanan: nimimerkin (viimeksi puhuneet ensin; rivin alussa perään `: `), `#channel` tai `/command`. Uusi `Tab` tarjoaa seuraavan |
| `PgUp`, `PgDn` | Vierittää rivejä; ylös vieritettynä saapuvat lasketaan oikeaan alakulmaan |
| `Ctrl+End` | Takaisin uusimpaan riviin |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Seuraava välilehti, edellinen |
| `Alt+1`...`Alt+9` | Sen numeroinen välilehti |
| `Ctrl+W` | Sulkee välilehden: kanavalta poistutaan, yksityiskeskustelu unohdetaan; tilassa suljetaan ikkuna |

Jokainen välilehti säilyttää siihen puoliksi kirjoitetun. Ikkunan *IRC*-valikossa ovat *Liity...*, *Avaa
yksityiskeskustelu...*, *Nimimerkki...*, *Poissa*, *Kanavaluettelo*, välilehdet, *Juttele nimimerkin kanssa* ja
*Whois nimimerkille* luettelon kohdistimen kohdalla olevalle nimimerkille, *Yhdistä uudelleen*, *Katkaise yhteys* ja
*Sulje*; `Enter` luettelon nimimerkillä avaa yksityiskeskustelun hänen kanssaan. Yhdistetyn ikkunan sulkeminen kysyy
ensin ja poistuu sitten verkosta lopetusviestin kanssa.

Rivi, joka ei ala `/`-merkillä, sanotaan välilehdelle. Nämä komennot ovat asiakkaan omia; muut lähetetään
palvelimelle sellaisinaan (`/knock #channel` on `KNOCK #channel`), ja `//text` sanoo tekstin kauttaviivoineen.

| Komento | Mitä se tekee |
|---|---|
| `/join #channel [key]` | Liittyy kanavalle (`#` voidaan jättää pois); useammalle pilkuin |
| `/part [#channel] [reason]` | Poistuu kanavalta |
| `/msg nick text`, `/query nick [text]` | Sanoo jotain yksityisesti; `/query` avaa sen välilehden |
| `/me text` | Toiminto: *\* me vilkuttaa* |
| `/notice target text`, `/ctcp nick command` | Ilmoitus, CTCP-kysely (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Vaihtaa nimimerkin |
| `/topic [text]` | Näyttää tai asettaa kanavan aiheen |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Potkaisee, estää (nimimerkistä tehdään `nick!*@*`), molemmat |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Antaa tai ottaa `@` ja `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Tilat; kutsu |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kuka joku on; ketkä ovat kanavalla; palvelimen kanavat |
| `/away [text]`, `/back` | Poissa viestin kera, ja takaisin |
| `/dcc send nick [file]`, `/dcc chat nick` | Lähettää tiedoston, tarjoaa keskustelua (katso *DCC* alla) |
| `/clear`, `/close` | Tyhjentää välilehden (täällä, ei sen lokia); sulkee sen |
| `/quit [reason]` | Poistuu verkosta; ikkuna jää |
| `/raw line` | Lähettää rivin palvelimelle sellaisenaan |

Muiden lähettämä lihavointi ja värit näytetään kuten mIRC ne näyttää (asetus *Näytä mIRC-värit* poistaa ne).
Lähettääksesi niitä kirjoita `%B` lihavointiin, `%C` ja värin numero väriin (`%C4red`), `%I` kursiiviin, `%U`
alleviivaukseen, `%R` käänteisväreihin, `%O` kaikkien lopettamiseen ja `%%` prosenttimerkkiin: `Ctrl+B` ja
`Ctrl+K` ovat Navigatorin omia näppäimiä.

Rivi, jossa mainitaan nimimerkki tai jokin *Korostussanat*-sanoista, on korostus: se maalataan korostettuna, sen
välilehti merkitään, päätteen äänimerkki soi, ja kun pääte ei ole edessä, työpöydän ilmoitus kertoo siitä.
Yksityisviesti lasketaan korostukseksi.

## Verkot

*Verkot...* luettelee tallennetut verkot, jotka ovat tiedostossa `networks.toml` laajennuksen datahakemistossa
(`~/.local/share/navigator/plugin-data/irc/`). *Lisää...* ja *Muokkaa...* avaavat yhden verkon:

- *Palvelimet*: kokeillaan vuorotellen, pilkuin eroteltuina, kirjoitettuina niin kuin *Yhdistä...* ne ottaa.
- *Nimimerkki* ja *Varanimimerkit*: käytettävä nimimerkki ja ne, joita kokeillaan, kun se on varattu (sitten
  nimimerkki, johon lisätään `_`). Tyhjänä nimimerkki on asetuksen *Nimimerkki* mukainen.
- *Käyttäjänimi*, *Oikea nimi*: mitä `WHOIS` näyttää.
- *SASL*: kirjautuminen verkon palveluihin ennen liittymistä mihinkään -- *PLAIN* tilillä *Tili* (muuten
  nimimerkillä) ja sen salasanalla, tai *EXTERNAL* asiakkaan varmenteella *Varmenne* (PEM-tiedosto avaimineen, jonka
  myös TLS esittää).
- *Palvelimen salasana*, *SASL-salasana* ja *NickServ-salasana*: säilytetään työpöydän avainnipussa, ei koskaan
  tiedostossa. Ilman avainnippua mitään ei säilytetä, ja SASL- ja NickServ-salasanat kysytään verkkoon
  yhdistettäessä.
- *Liity automaattisesti*: kanavat, joille liitytään yhteyden jälkeen, pilkuin eroteltuina; `#channel key` kanavalle,
  jolla on avain.
- *Komennot*: kirjoitetaan yhteyden jälkeen ennen liittymistä: `/mode me +x; /msg HostServ ON`, erottimena `;`.
- *Tunnistaudu NickServille*: yhteyden jälkeen NickServille lähetetään `IDENTIFY` -- verkolle, jossa ei ole SASL:ää.
- *Yhdistä käynnistyessä*: verkkoon yhdistetään, kun Navigator käynnistyy (kun asetus *Yhdistä käynnistyessä* on
  päällä).

Katkennut yhteys muodostetaan uudelleen joka kerta pitenevän odotuksen jälkeen, ja kanaville, joilla oltiin,
liitytään uudelleen. Kaksi minuuttia hiljaa ollutta palvelinta kysytään, onko se paikalla; jos se on hiljaa vielä
kaksi minuuttia, siitä poistutaan ja siihen yhdistetään uudelleen. Lähetettävä lähtee palvelimen tahdissa, joten
pitkää liitettä ei pidetä tulvimisena.

*Valinnat > Tallenna työpöytä* säilyttää jokaisen verkon ikkunan ja sen välilehdet: työpöydän lataaminen yhdistää
uudelleen ja liittyy kanaville uudelleen.

## Lokit

Kunkin välilehden rivit kirjoitetaan laajennuksen datahakemistoon tiedostoon `logs/NETWORK/TAB/YYYY-MM-DD.log`
pelkkänä tekstinä, rivi kerrallaan -- `12:00:05 <ada> morning all` --, jonka `F3` näyttää. Kun välilehti avautuu
uudelleen, sen viimeiset rivit luetaan takaisin sen lokeista rivin *Rivit lokista* yläpuolelle. *Loki jokaisesta
välilehdestä* poistaa lokit käytöstä.

## DCC

DCC lähettää tiedostoja ja keskusteluja suoraan kahden asiakkaan välillä, ilman palvelinta.

- Tarjotusta tiedostosta kysytään, ja sen nimi ja koko kerrotaan. Hyväksytty tiedosto menee hakemistoon
  *Lataushakemisto* -- muuten työpöydän lataushakemistoon, muuten `downloads` laajennuksen datahakemistossa --,
  uudella nimellä, jos samanniminen on jo olemassa; jos siellä on lyhyempi samanniminen tiedosto, pyydetään sen
  loppu.
- `/dcc send nick file` tai *Lähetä IRC DCC:llä...* paneelin tiedoston oikean napsautuksen valikossa tarjoaa
  tiedoston; pelkkä `/dcc send nick` kysyy mikä, ja tarjoaa ensin paneelin kohdistimen kohdalla olevaa tiedostoa.
- `/dcc chat nick` tai tarjottu ja hyväksytty keskustelu avaa välilehden nimeltä `=nick`, jossa kirjoitettu menee
  suoraan toiselle osapuolelle.
- *Siirrot* luettelee jokaisen siirron: vastaanotettu (`<-`) tai lähetetty (`->`), kuinka paljon siitä, kuinka
  nopeasti tai miten se päättyi. `Del` peruu kohdistimen kohdalla olevan.

Reitittimen takana toisen asiakkaan on tavoitettava tämä: aseta *DCC-portit* (`5000-5010`) ja ohjaa ne tähän
tietokoneeseen, ja *DCC-osoite* siksi osoitteeksi, jonka ulkopuoli näkee.

## Asetukset

*Valinnat > Asetukset > IRC-asiakas* sisältää oletusarvoiset *Nimimerkki* ja *Oikea nimi*, *Lopetusviesti*,
*Korostussanat* (pilkuin eroteltuina), miten kunkin rivin aika näytetään (*Ajan muoto*, kuten `%H:%M`; tyhjä --
ei näytetä), kuinka monta riviä kukin välilehti säilyttää, sekä valitsimet: *Näytä mIRC-värit*, *Äänimerkki
korostuksesta*, *Ilmoita korostuksesta*, *Loki jokaisesta välilehdestä* ja *Yhdistä käynnistyessä*; sekä DCC:n
*Lataushakemisto*, *DCC-portit* ja *DCC-osoite*.
