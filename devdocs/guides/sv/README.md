<!-- source: 224a1c60d88c -->
# Programmeringsguider

Varje guide har lite prosa och mycket kod. Läs dem i ordning första gången: var och en bygger på de föregående.
Namnen länkar till [biblioteksreferensen](../../reference/README.md).

## navkit: programmets kärna

1. [Översikt](01-overview.md) -- de tre lagren, kodförrådet, ett första program
2. [Händelseloopen](02-event-loop.md) -- en enda asyncio-loop, omgångar, effekter, bildrutor, uppgifter och trådar
3. [Widgetar](03-widgets.md) -- geometri, ritning, fokus, inmatning, widgetträdet och dess livscykel
4. [Reaktiva värden](04-reactive.md) -- `reactive`, `computed`, `effect` och bindningar
5. [Händelser, kommandon och tangenter](05-events-commands-keys.md) -- att skicka händelser, kommandon,
   tangenttabeller, tangentraden
6. [Formatmallar](06-stylesheets.md) -- `.nss`, kaskaden, delar och stilegenskaper

## navml: märkspråk och widgetbiblioteket

7. [Språket `.nml`](07-nml-syntax.md) -- ett dokument från början till slut
8. [Komponenter](08-components.md) -- märkningshalvan och Python-halvan, `navml build`, mixiner
9. [Dialogrutor och kontroller](09-dialogs-and-controls.md) -- att bygga en dialogruta, köra den och läsa svaret
10. [Fönster och menyer](10-windows-and-menus.md) -- skrivbordet, fönster, menyraden, snabbmenyer
11. [Widgetar från Python](11-widgets-from-python.md) -- skapa, ändra, binda, ta bort och stänga i kod
12. [Databasen](12-database.md) -- modeller, frågor och modelldokument
13. [Översättning och text från höger till vänster](13-i18n.md) -- `tr`, kataloger, att rita text så att bidi
    fungerar

[Widgetutställningen](widgets/README.md) har en sida för varje gemensam widget: en bild, märkningen, samma sak i
Python, dess egenskaper och tangenter.

## Navigator: filhanteraren

14. [Inuti Navigator](14-navigator-app.md) -- programmet, paneler, kommandon, inställningar, filåtgärder, enheter
15. [Skriva ett insticksprogram](15-plugins.md) -- ett insticksprogram från `plugin.toml` till ett registrerat
    kommando
16. [Testning](16-testing.md) -- köra ett program utan skärm (headless) och kontrollera det
17. [Utöka redigeraren och visaren](17-editor-extensions.md) -- redigerartillägg och deras markeringar, kommandon i
    redigeraren, rutor bredvid texten, återgivning som F3 gör
