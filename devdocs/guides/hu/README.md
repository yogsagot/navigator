<!-- source: 224a1c60d88c -->
# Programozási útmutatók

Minden útmutató kevés prózából és sok kódból áll. Először sorrendben olvassa őket: mindegyik az előzőkre épít.
A nevek a [könyvtári referenciára](../../reference/README.md) mutatnak.

## navkit: az alkalmazás magja

1. [Áttekintés](01-overview.md) -- a három réteg, a tároló, egy első alkalmazás
2. [Az eseményhurok](02-event-loop.md) -- egyetlen asyncio-hurok, kötegek, effektek, képkockák, feladatok és szálak
3. [Widgetek](03-widgets.md) -- geometria, rajzolás, fókusz, bevitel, a widgetfa és életciklusa
4. [Reaktív értékek](04-reactive.md) -- `reactive`, `computed`, `effect` és a kötések
5. [Események, parancsok és billentyűk](05-events-commands-keys.md) -- események küldése, parancsok,
   billentyűtáblák, a billentyűsor
6. [Stíluslapok](06-stylesheets.md) -- `.nss`, a kaszkád, a részek és a stílustulajdonságok

## navml: a jelölőnyelv és a widgetkönyvtár

7. [A `.nml` nyelv](07-nml-syntax.md) -- egy dokumentum elejétől a végéig
8. [Komponensek](08-components.md) -- a jelölés és a Python fele, `navml build`, mixinek
9. [Párbeszédablakok és vezérlőelemek](09-dialogs-and-controls.md) -- párbeszédablak felépítése, futtatása és a
   válasz kiolvasása
10. [Ablakok és menük](10-windows-and-menus.md) -- az asztal, az ablakok, a menüsor, a helyi menük
11. [Widgetek Pythonból](11-widgets-from-python.md) -- létrehozás, módosítás, kötés, eltávolítás és bezárás kódból
12. [Az adatbázis](12-database.md) -- modellek, lekérdezések és modelldokumentumok
13. [Fordítás és jobbról balra írt szöveg](13-i18n.md) -- `tr`, katalógusok, szöveg rajzolása bidi-biztos módon

A [widgetbemutató](widgets/README.md) minden közös widgetnek külön oldalt ad: egy képet, a jelölést, ugyanezt
Pythonban, a tulajdonságait és a billentyűit.

## Navigator: a fájlkezelő

14. [A Navigator belülről](14-navigator-app.md) -- az alkalmazás, a panelek, a parancsok, a beállítások, a
    fájlműveletek, a meghajtók
15. [Bővítmény írása](15-plugins.md) -- egy bővítmény a `plugin.toml`-tól a regisztrált parancsig
16. [Tesztelés](16-testing.md) -- alkalmazás futtatása képernyő nélkül (headless) és ellenőrzések rajta
17. [A szerkesztő és a megjelenítő bővítése](17-editor-extensions.md) -- szerkesztő-kiterjesztések és jelöléseik, parancsok
    a szerkesztőn, ablaktáblák a szöveg mellett, megjelenítés úgy, ahogy az F3 teszi
