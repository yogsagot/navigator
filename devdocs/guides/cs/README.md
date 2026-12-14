<!-- source: 224a1c60d88c -->
# Programátorské příručky

Každá příručka obsahuje málo prózy a hodně kódu. Poprvé je čtěte popořadě: každá navazuje na ty předchozí.
Názvy odkazují do [referenční příručky knihovny](../../reference/README.md).

## navkit: jádro aplikace

1. [Přehled](01-overview.md) -- tři vrstvy, repozitář, první aplikace
2. [Smyčka událostí](02-event-loop.md) -- jedna smyčka asyncio, dávky, efekty, snímky, úlohy a vlákna
3. [Widgety](03-widgets.md) -- geometrie, vykreslování, fokus, vstup, strom widgetů a jeho životní cyklus
4. [Reaktivní hodnoty](04-reactive.md) -- `reactive`, `computed`, `effect` a vazby
5. [Události, příkazy a klávesy](05-events-commands-keys.md) -- odesílání událostí, příkazy, tabulky kláves, řádek
   kláves
6. [Šablony stylů](06-stylesheets.md) -- `.nss`, kaskáda, části a vlastnosti stylu

## navml: značkování a knihovna widgetů

7. [Jazyk `.nml`](07-nml-syntax.md) -- dokument od začátku do konce
8. [Komponenty](08-components.md) -- polovina ve značkování a polovina v Pythonu, `navml build`, mixiny
9. [Dialogová okna a ovládací prvky](09-dialogs-and-controls.md) -- jak sestavit dialogové okno, spustit ho a
   přečíst jeho odpověď
10. [Okna a nabídky](10-windows-and-menus.md) -- plocha, okna, lišta nabídek, místní nabídky
11. [Widgety z Pythonu](11-widgets-from-python.md) -- vytváření, změny, vazby, odebírání a zavírání v kódu
12. [Databáze](12-database.md) -- modely, dotazy a dokumenty modelů
13. [Překlad a text zprava doleva](13-i18n.md) -- `tr`, katalogy, vykreslování textu bezpečné pro bidi

[Přehlídka widgetů](widgets/README.md) má stránku pro každý sdílený widget: obrázek, značkování, totéž
v Pythonu, jeho vlastnosti a klávesy.

## Navigator: správce souborů

14. [Uvnitř Navigatoru](14-navigator-app.md) -- aplikace, panely, příkazy, nastavení, souborové operace, jednotky
15. [Psaní zásuvného modulu](15-plugins.md) -- zásuvný modul od `plugin.toml` po zaregistrovaný příkaz
16. [Testování](16-testing.md) -- spuštění aplikace bez obrazovky (headless) a ověřování v ní
17. [Rozšíření editoru a prohlížeče](17-editor-extensions.md) -- rozšíření editoru a jejich značky, příkazy nad
    editorem, panely vedle textu, vykreslování tak, jak to dělá F3
