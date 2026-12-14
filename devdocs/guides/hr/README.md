<!-- source: 224a1c60d88c -->
# Programerski vodiči

Svaki vodič ima malo proze i mnogo koda. Prvi ih put čitajte redom: svaki se nadovezuje na prethodne.
Nazivi vode u [referentni priručnik knjižnice](../../reference/README.md).

## navkit: jezgra aplikacije

1. [Pregled](01-overview.md) -- tri sloja, repozitorij, prva aplikacija
2. [Petlja događaja](02-event-loop.md) -- jedna asyncio petlja, skupine, efekti, okviri, zadaci i niti
3. [Widgeti](03-widgets.md) -- geometrija, iscrtavanje, fokus, unos, stablo widgeta i njegov životni ciklus
4. [Reaktivne vrijednosti](04-reactive.md) -- `reactive`, `computed`, `effect` i vezanja
5. [Događaji, naredbe i tipke](05-events-commands-keys.md) -- odašiljanje događaja, naredbe, tablice tipki, traka
   tipki
6. [Stilske tablice](06-stylesheets.md) -- `.nss`, kaskada, dijelovi i stilska svojstva

## navml: označavanje i knjižnica widgeta

7. [Jezik `.nml`](07-nml-syntax.md) -- dokument od vrha do dna
8. [Komponente](08-components.md) -- polovice u označavanju i u Pythonu, `navml build`, mixini
9. [Dijaloški okviri i kontrole](09-dialogs-and-controls.md) -- izrada dijaloškog okvira, pokretanje, čitanje odgovora
10. [Prozori i izbornici](10-windows-and-menus.md) -- radna površina, prozori, traka izbornika, kontekstni izbornici
11. [Widgeti iz Pythona](11-widgets-from-python.md) -- stvaranje, mijenjanje, vezanje, uklanjanje i zatvaranje u kodu
12. [Baza podataka](12-database.md) -- modeli, upiti i dokumenti modela
13. [Prijevod i tekst zdesna nalijevo](13-i18n.md) -- `tr`, katalozi, iscrtavanje teksta sigurno za bidi

[Izložba widgeta](widgets/README.md) ima stranicu za svaki zajednički widget: sliku, označavanje, isto u Pythonu, njegova
svojstva i tipke.

## Navigator: upravitelj datoteka

14. [Unutar Navigatora](14-navigator-app.md) -- aplikacija, ploče, naredbe, postavke, operacije nad datotekama, pogoni
15. [Pisanje dodatka](15-plugins.md) -- dodatak od `plugin.toml` do registrirane naredbe
16. [Testiranje](16-testing.md) -- pokretanje aplikacije bez zaslona i provjere nad njom
17. [Proširivanje uređivača i preglednika](17-editor-extensions.md) -- proširenja uređivača i njihove oznake, naredbe
    na uređivaču, okna pokraj teksta, prikazivanje kao u F3
