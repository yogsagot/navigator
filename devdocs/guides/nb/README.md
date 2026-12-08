<!-- source: a9fdce2f5141 -->
# Programmeringsveiledninger

Hver veiledning har lite prosa og mye kode. Les dem i rekkefølge første gang: hver bygger på de foregående.
Navnene lenker til [bibliotekreferansen](../../reference/README.md).

## navkit: programkjernen

1. [Oversikt](01-overview.md) -- de tre lagene, depotet, et første program
2. [Hendelsesløkken](02-event-loop.md) -- én asyncio-løkke, bunter, effekter, bilder, oppgaver og tråder
3. [Widgeter](03-widgets.md) -- geometri, tegning, fokus, inndata, widgettreet og livssyklusen
4. [Reaktive verdier](04-reactive.md) -- `reactive`, `computed`, `effect` og bindinger
5. [Hendelser, kommandoer og taster](05-events-commands-keys.md) -- å sende hendelser, kommandoer, tastetabeller,
   tastelinjen
6. [Stilark](06-stylesheets.md) -- `.nss`, kaskaden, deler og stilegenskaper

## navml: markering og widgetbiblioteket

7. [Språket `.nml`](07-nml-syntax.md) -- et dokument fra topp til bunn
8. [Komponenter](08-components.md) -- markerings- og Python-halvdeler, `navml build`, mixiner
9. [Dialogbokser og kontroller](09-dialogs-and-controls.md) -- å bygge en dialogboks, kjøre den og lese svaret
10. [Vinduer og menyer](10-windows-and-menus.md) -- skrivebordet, vinduer, menylinjen, kontekstmenyer
11. [Widgeter fra Python](11-widgets-from-python.md) -- opprette, endre, binde, fjerne og lukke i kode
12. [Databasen](12-database.md) -- modeller, spørringer og modelldokumenter
13. [Oversettelse og høyre-til-venstre-tekst](13-i18n.md) -- `tr`, kataloger, å tegne tekst trygt for bidi

## Navigator: filbehandleren

14. [Inne i Navigator](14-navigator-app.md) -- programmet, paneler, kommandoer, innstillinger, filoperasjoner,
    stasjoner
15. [Skrive en utvidelse](15-plugins.md) -- en utvidelse fra `plugin.toml` til en registrert kommando
16. [Testing](16-testing.md) -- å kjøre et program uten skjerm (headless) og kontrollere resultatet
