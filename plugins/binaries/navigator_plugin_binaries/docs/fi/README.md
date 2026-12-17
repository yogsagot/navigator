# Binäärit

binaries-laajennus näyttää, mikä suoritettava tiedosto tai kirjasto on. `F3` sellaisen kohdalla avaa sen puuna samaan
tapaan kuin `F3` näyttää JSON-tiedoston datan: avaa haara `Enter`- tai `Right`-näppäimellä, etsi `F7`:llä, kopioi arvo
`Ctrl+Shift+C`:llä. `Shift+F3` siirtyy tiedoston tavuihin, ja `Alt+F3` näyttää tavut heti alusta alkaen.

Tiedosto tunnistetaan sen ensimmäisistä tavuista eikä nimestä, joten myös ohjelma ilman päätettä aukeaa:

| Laji | Mistä se tulee |
|---|---|
| ELF | Linux, BSD:t ja useimmat muut Unix-järjestelmät: ohjelmat, `.so`-kirjastot, `.o`-objektit, ytimen moduulit |
| PE | Windows ja EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS ja iOS, myös universaalitiedostot, joissa on useita arkkitehtuureja |

## Mitä puussa on

- **Tiedosto**: polku, koko ja laji.
- **Otsake**: 32 tai 64 bittiä, tavujärjestys, suoritin, tyyppi (ohjelma, kirjasto, objekti), aloituskohta. ELF:ssä
  ohjelman tulkki (dynaaminen linkittäjä).
- **Ohjelmaotsakkeet**, **Osiot** (ELF, PE), **Latauskomennot** ja **Segmentit** (Mach-O): missä kukin osa on
  tiedostossa ja muistissa.
- **Dynaaminen** (ELF): kirjastot, joita se tarvitsee, sen oma soname ja sen ajopolut.
- **Tarvittavat kirjastot**: jokainen kirjasto, jonka se lataa, ja mistä se löytyisi tältä tietokoneelta, tai *ei
  löydy*. ELF:ssä tämä on se, mitä dynaaminen linkittäjä tekisi: ajopolut, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` ja
  oletushakemistot, ja vain saman suorittimen ja koon kirjasto kelpaa. **Kaikki ladatut kirjastot** seuraa myös
  kirjastojen omia tarpeita, kuten `ldd` tekee, ajamatta mitään. Windows-tiedostolle etsitään vain sen omasta
  hakemistosta.
- **Symbolit**, **Dynaamiset symbolit** (ELF, Mach-O), **Tuonnit** ja **Viennit** (PE): jokainen nimi, sen laji ja sen
  osoite, tai *määrittelemätön*, kun sen tarjoaa jokin toinen kirjasto.
- **Merkkijonot**: tiedoston luettavan tekstin jaksot, sellaisina kuin `strings` ne löytää, kukin siirtymänsä alla.
- **Ongelmat**: mitä ei voitu lukea, kun tiedosto on vioittunut tai katkennut. Se, mikä voitiin lukea, näytetään
  silti.

Suuri tiedosto luetaan *Luetaan tiedostoa* -ruudun alla, jonka `Esc` peruu. Vain levyllä olevat tiedostot luetaan näin;
muulla asemalla `F3` näyttää tavut.

Paneelin hiiren oikean painikkeen valikossa on *Laajennukset*-kohdan alla suoritettavan tiedoston tai kirjaston
kohdalla *Binääritiedot*, joka avaa puun silloinkin, kun `F3` on asetettu näyttämään tavut.

## Asetukset

`Valinnat > Asetukset > Binäärit`:

| Asetus | Mitä se tekee |
|---|---|
| *F3 avaa suoritettavan tiedoston tiedot* | Pois päältä `F3` näyttää binäärin tavut kuten minkä tahansa tiedoston; hiiren oikean painikkeen valikko (*Laajennukset*-kohdan alla) avaa puun edelleen |
| *Lyhin merkkijono* | Pienin määrä peräkkäisiä merkkejä, joka lasketaan merkkijonoksi (aluksi 6) |
| *Enintään merkkijonoja* | Suurin määrä merkkijonoja, jonka puu sisältää (aluksi 50000); 0 ei listaa yhtään ja lukee nopeammin |
