<!-- source: a9fdce2f5141 -->
# Ghiduri de programare

Fiecare ghid are puțină proză și mult cod. Prima dată citiți-le în ordine: fiecare se sprijină pe cele dinainte.
Numele duc la [referința bibliotecii](../../reference/README.md).

## navkit: nucleul aplicației

1. [Prezentare generală](01-overview.md) -- cele trei straturi, depozitul, o primă aplicație
2. [Bucla de evenimente](02-event-loop.md) -- o singură buclă asyncio, loturi, efecte, cadre, task-uri și fire de
   execuție
3. [Widgeturi](03-widgets.md) -- geometrie, desenare, focus, intrare, arborele de widgeturi și ciclul său de viață
4. [Valori reactive](04-reactive.md) -- `reactive`, `computed`, `effect` și legările
5. [Evenimente, comenzi și taste](05-events-commands-keys.md) -- emiterea evenimentelor, comenzi, tabele de taste,
   bara de taste
6. [Foi de stil](06-stylesheets.md) -- `.nss`, cascada, părțile și proprietățile de stil

## navml: marcajul și biblioteca de widgeturi

7. [Limbajul `.nml`](07-nml-syntax.md) -- un document de la început până la sfârșit
8. [Componente](08-components.md) -- jumătatea de marcaj și cea Python, `navml build`, mixinuri
9. [Casete de dialog și controale](09-dialogs-and-controls.md) -- construirea unei casete de dialog, rularea ei,
   citirea răspunsului
10. [Ferestre și meniuri](10-windows-and-menus.md) -- desktopul, ferestrele, bara de meniu, meniurile contextuale
11. [Widgeturi din Python](11-widgets-from-python.md) -- crearea, modificarea, legarea, eliminarea și închiderea din cod
12. [Baza de date](12-database.md) -- modele, interogări și documente de model
13. [Traducere și text de la dreapta la stânga](13-i18n.md) -- `tr`, cataloage, desenarea textului sigură pentru bidi

## Navigator: managerul de fișiere

14. [Navigator pe dinăuntru](14-navigator-app.md) -- aplicația, panourile, comenzile, setările, operațiile cu
    fișiere, unitățile
15. [Scrierea unui plugin](15-plugins.md) -- un plugin de la `plugin.toml` până la o comandă înregistrată
16. [Testare](16-testing.md) -- rularea unei aplicații fără ecran (headless) și verificările asupra ei
