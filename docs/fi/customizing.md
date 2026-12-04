# Näppäimet ja värit

## Näppäinsidokset

*Valinnat > Määritykset > Näppäinsidokset* muuttaa, mikä näppäin tekee mitäkin. Näppäimet on lueteltu osissa, yksi kutakin paikkaa kohti, jossa ne toimivat: kaikkialla, tiedostonhallinnassa, muokkaimessa, katselimessa, valintaikkunoissa ja niin edelleen.

![Näppäinsidokset-ikkuna: osat vasemmalla, yhden osan komennot näppäimineen ja painikkeet oikealla](shots/key-bindings.svg)

Valitse komento ja paina näppäintä, jonka haluat sille.

*Tallenna* kirjoittaa koko joukon tiedostoon ja *Lataa* lukee sellaisen. Navigatorin mukana tulee neljä joukkoa: oletus sekä WordStarin, DOS Navigator 1.51:n ja Emacsin mukaiset.

Sidokset tallennetaan tiedostoon `keybindings.ini` asetushakemistossa. Näppäimet, jotka liikuttavat kohdistinta luetteloissa ja tekstissä, ovat kiinteät.

## Värit

*Valinnat > Värit* muuttaa käytössä olevan teeman värejä.

![Värit-ikkuna: valittuna ryhmä File Panel, sen kohteet, edustan ja taustan värit, määritteet sekä teksti esimerkkinä](shots/colors.svg)

- *Ryhmä* ja *Kohde* valitsevat, mitä väritetään.
- *Edusta* ja *Tausta* valitsevat kuudestatoista väristä; niiden vieressä olevat rivit hyväksyvät minkä tahansa värin nimenä tai muodossa `#rrggbb`.
- Viisi ruutua asettaa lihavoinnin, himmennyksen, kursiivin, alleviivauksen ja käänteisvärin. Ruutu, jossa näkyy `?`, jättää määritteen sellaiseksi kuin kohde sen perii.

Näyttö seuraa muutoksia. *OK* säilyttää muutokset tälle teemalle; *Peruuta* palauttaa kaiken.

*Tallenna paletti* tallentaa värit omaksi teemaksesi, jonka `--theme` ja *Lataa paletti* sitten löytävät. *Lataa paletti* ottaa toisen teeman värit.

Jos haluat käyttää toista teemaa, käynnistä Navigator valitsimella `--theme NAME`; `--list-themes` nimeää ne.
