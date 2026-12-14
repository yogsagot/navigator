<!-- source: 224a1c60d88c -->
# Programmeringsguider

Hver guide har lidt prosa og meget kode. Læs dem i rækkefølge første gang: hver bygger på de foregående.
Navnene linker til [biblioteksreferencen](../../reference/README.md).

## navkit: programmets kerne

1. [Oversigt](01-overview.md) -- de tre lag, repositoriet, et første program
2. [Hændelsesløkken](02-event-loop.md) -- én asyncio-løkke, batches, effekter, frames, opgaver og tråde
3. [Widgets](03-widgets.md) -- geometri, tegning, fokus, input, widgettræet og dets livscyklus
4. [Reaktive værdier](04-reactive.md) -- `reactive`, `computed`, `effect` og bindinger
5. [Hændelser, kommandoer og taster](05-events-commands-keys.md) -- at udsende hændelser, kommandoer, tastetabeller,
   tastelinjen
6. [Stylesheets](06-stylesheets.md) -- `.nss`, kaskaden, dele og stilegenskaber

## navml: markup og widgetbiblioteket

7. [Sproget `.nml`](07-nml-syntax.md) -- et dokument fra top til bund
8. [Komponenter](08-components.md) -- markup- og Python-halvdele, `navml build`, mixins
9. [Dialogbokse og kontrolelementer](09-dialogs-and-controls.md) -- at bygge en dialogboks, køre den og læse dens svar
10. [Vinduer og menuer](10-windows-and-menus.md) -- skrivebordet, vinduer, menulinjen, kontekstmenuer
11. [Widgets fra Python](11-widgets-from-python.md) -- at oprette, ændre, binde, fjerne og lukke i kode
12. [Databasen](12-database.md) -- modeller, forespørgsler og modeldokumenter
13. [Oversættelse og tekst fra højre mod venstre](13-i18n.md) -- `tr`, kataloger, at tegne tekst bidi-sikkert

[Widgetshowroommet](widgets/README.md) har en side for hver delt widget: et billede, markuppen, det samme i
Python, dens egenskaber og taster.

## Navigator: filhåndteringen

14. [Navigator indefra](14-navigator-app.md) -- programmet, paneler, kommandoer, indstillinger, filoperationer, drev
15. [At skrive et plugin](15-plugins.md) -- et plugin fra `plugin.toml` til en registreret kommando
16. [Test](16-testing.md) -- at køre et program headless og kontrollere det
17. [At udvide editoren og fremviseren](17-editor-extensions.md) -- editorudvidelser og deres markeringer, kommandoer
    i editoren, ruder ved siden af teksten, gengivelse som F3 gør det
