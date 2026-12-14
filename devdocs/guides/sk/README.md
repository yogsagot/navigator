<!-- source: 224a1c60d88c -->
# Programátorské príručky

Každá príručka má málo prózy a veľa kódu. Prvýkrát ich čítajte po poradí: každá nadväzuje na predchádzajúce.
Názvy odkazujú do [referenčnej príručky knižnice](../../reference/README.md).

## navkit: jadro aplikácie

1. [Prehľad](01-overview.md) -- tri vrstvy, repozitár, prvá aplikácia
2. [Slučka udalostí](02-event-loop.md) -- jedna slučka asyncio, dávky, efekty, snímky, úlohy a vlákna
3. [Widgety](03-widgets.md) -- geometria, vykresľovanie, fokus, vstup, strom widgetov a jeho životný cyklus
4. [Reaktívne hodnoty](04-reactive.md) -- `reactive`, `computed`, `effect` a väzby
5. [Udalosti, príkazy a klávesy](05-events-commands-keys.md) -- vysielanie udalostí, príkazy, tabuľky klávesov,
   lišta klávesov
6. [Šablóny štýlov](06-stylesheets.md) -- `.nss`, kaskáda, časti a vlastnosti štýlu

## navml: značkovanie a knižnica widgetov

7. [Jazyk `.nml`](07-nml-syntax.md) -- dokument od začiatku do konca
8. [Komponenty](08-components.md) -- polovica v značkovaní a v Pythone, `navml build`, mixiny
9. [Dialógové okná a ovládacie prvky](09-dialogs-and-controls.md) -- zostavenie dialógu, jeho spustenie a prečítanie
   odpovede
10. [Okná a ponuky](10-windows-and-menus.md) -- pracovná plocha, okná, lišta ponúk, kontextové ponuky
11. [Widgety z Pythonu](11-widgets-from-python.md) -- vytváranie, zmena, väzby, odstraňovanie a zatváranie v kóde
12. [Databáza](12-database.md) -- modely, dopyty a dokumenty modelov
13. [Preklad a text sprava doľava](13-i18n.md) -- `tr`, katalógy, vykresľovanie textu bezpečné pre bidi

[Prehliadka widgetov](widgets/README.md) má stránku pre každý spoločný widget: obrázok, značkovanie, to isté
v Pythone, jeho vlastnosti a klávesy.

## Navigator: správca súborov

14. [Navigator zvnútra](14-navigator-app.md) -- aplikácia, panely, príkazy, nastavenia, operácie so súbormi, jednotky
15. [Písanie zásuvného modulu](15-plugins.md) -- zásuvný modul od `plugin.toml` po zaregistrovaný príkaz
16. [Testovanie](16-testing.md) -- spustenie aplikácie bez obrazovky (headless) a overovanie jej stavu
17. [Rozširovanie editora a prehliadača](17-editor-extensions.md) -- rozšírenia editora a ich značky, príkazy
    v editore, podokná vedľa textu, vykresľovanie ako F3
