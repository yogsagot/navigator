<!-- source: 224a1c60d88c -->
# Programerski vodniki

Vsak vodnik ima malo besedila in veliko kode. Ob prvem branju jih berite po vrsti: vsak gradi na prejšnjih. Imena vodijo v [referenčni priročnik knjižnice](../../reference/README.md).

## navkit: jedro aplikacije

1. [Pregled](01-overview.md) -- tri plasti, repozitorij, prva aplikacija
2. [Zanka dogodkov](02-event-loop.md) -- ena zanka asyncio, paketi, učinki, sličice, opravila in niti
3. [Gradniki](03-widgets.md) -- geometrija, izris, fokus, vhod, drevo gradnikov in njegov življenjski cikel
4. [Reaktivne vrednosti](04-reactive.md) -- `reactive`, `computed`, `effect` in vezave
5. [Dogodki, ukazi in tipke](05-events-commands-keys.md) -- pošiljanje dogodkov, ukazi, tabele tipk, vrstica tipk
6. [Slogovne datoteke](06-stylesheets.md) -- `.nss`, kaskada, deli in slogovne lastnosti

## navml: oznake in knjižnica gradnikov

7. [Jezik `.nml`](07-nml-syntax.md) -- dokument od začetka do konca
8. [Komponente](08-components.md) -- polovica v oznakah in polovica v Pythonu, `navml build`, mešalni razredi
9. [Pogovorna okna in kontrolniki](09-dialogs-and-controls.md) -- kako sestaviti pogovorno okno, ga zagnati in prebrati njegov odgovor
10. [Okna in meniji](10-windows-and-menus.md) -- namizje, okna, menijska vrstica, kontekstni meniji
11. [Gradniki iz Pythona](11-widgets-from-python.md) -- ustvarjanje, spreminjanje, vezava, odstranjevanje in zapiranje v kodi
12. [Podatkovna zbirka](12-database.md) -- modeli, poizvedbe in dokumenti modelov
13. [Prevajanje in besedilo od desne proti levi](13-i18n.md) -- `tr`, katalogi, izris besedila, ki je varen za bidi

[Razstava gradnikov](widgets/README.md) ima stran za vsak skupni gradnik: sliko, oznake, isto v Pythonu, njegove
lastnosti in tipke.

## Navigator: upravitelj datotek

14. [Navigator od znotraj](14-navigator-app.md) -- aplikacija, plošče, ukazi, nastavitve, datotečne operacije, pogoni
15. [Pisanje vtičnika](15-plugins.md) -- vtičnik od `plugin.toml` do registriranega ukaza
16. [Testiranje](16-testing.md) -- zagon aplikacije brez zaslona in preverjanje v njej
17. [Razširitev urejevalnika in pregledovalnika](17-editor-extensions.md) -- razširitve urejevalnika in njihove označbe, ukazi
    na urejevalniku, podokna ob besedilu, izris, kot ga naredi F3
