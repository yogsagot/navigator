<!-- source: 224a1c60d88c -->
# Ohjelmointioppaat

Jokaisessa oppaassa on vähän proosaa ja paljon koodia. Lue ne ensimmäisellä kerralla järjestyksessä: kukin
rakentuu edellisten varaan. Nimet ovat linkkejä [kirjastoviitteeseen](../../reference/README.md).

## navkit: sovelluksen ydin

1. [Yleiskatsaus](01-overview.md) -- kolme kerrosta, repositorio, ensimmäinen sovellus
2. [Tapahtumasilmukka](02-event-loop.md) -- yksi asyncio-silmukka, erät, efektit, ruudut, tehtävät ja säikeet
3. [Widgetit](03-widgets.md) -- geometria, piirtäminen, kohdistus, syöte, widgetpuu ja sen elinkaari
4. [Reaktiiviset arvot](04-reactive.md) -- `reactive`, `computed`, `effect` ja sidonnat
5. [Tapahtumat, komennot ja näppäimet](05-events-commands-keys.md) -- tapahtumien lähettäminen, komennot,
   näppäintaulukot, näppäinrivi
6. [Tyylitiedostot](06-stylesheets.md) -- `.nss`, kaskadi, osat ja tyyliominaisuudet

## navml: merkintäkieli ja widgetkirjasto

7. [`.nml`-kieli](07-nml-syntax.md) -- dokumentti alusta loppuun
8. [Komponentit](08-components.md) -- merkintäpuoli ja Python-puoli, `navml build`, mixin-luokat
9. [Valintaikkunat ja ohjausobjektit](09-dialogs-and-controls.md) -- valintaikkunan rakentaminen, suorittaminen ja
   sen vastauksen lukeminen
10. [Ikkunat ja valikot](10-windows-and-menus.md) -- työpöytä, ikkunat, valikkorivi, kontekstivalikot
11. [Widgetit Pythonista](11-widgets-from-python.md) -- luominen, muuttaminen, sitominen, poistaminen ja sulkeminen
    koodissa
12. [Tietokanta](12-database.md) -- mallit, kyselyt ja mallidokumentit
13. [Käännökset ja oikealta vasemmalle kirjoitettu teksti](13-i18n.md) -- `tr`, käännösluettelot, tekstin
    piirtäminen bidi-turvallisesti

[Widgetesittelyssä](widgets/README.md) on sivu jokaiselle yhteiselle widgetille: kuva, merkintä, sama Pythonilla,
sen ominaisuudet ja näppäimet.

## Navigator: tiedostonhallinta

14. [Navigator sisältä päin](14-navigator-app.md) -- sovellus, paneelit, komennot, asetukset, tiedostotoiminnot,
    asemat
15. [Laajennuksen kirjoittaminen](15-plugins.md) -- laajennus `plugin.toml`-tiedostosta rekisteröityyn komentoon
16. [Testaus](16-testing.md) -- sovelluksen ajaminen ilman näyttöä ja väittämät sitä vastaan
17. [Muokkaimen ja katselimen laajentaminen](17-editor-extensions.md) -- muokkainlaajennukset ja niiden merkinnät,
    komennot muokkaimessa, ruudut tekstin vieressä, piirtäminen kuten F3
