<!-- source: 224a1c60d88c -->
# Programmeerhandleidingen

Elke handleiding heeft weinig proza en veel code. Lees ze de eerste keer op volgorde: elke bouwt voort op de vorige.
Namen verwijzen naar de [bibliotheekreferentie](../../reference/README.md).

## navkit: de applicatiekern

1. [Overzicht](01-overview.md) -- de drie lagen, de repository, een eerste applicatie
2. [De eventloop](02-event-loop.md) -- één asyncio-loop, batches, effecten, frames, taken en threads
3. [Widgets](03-widgets.md) -- geometrie, tekenen, focus, invoer, de widgetboom en zijn levenscyclus
4. [Reactieve waarden](04-reactive.md) -- `reactive`, `computed`, `effect` en bindingen
5. [Events, opdrachten en toetsen](05-events-commands-keys.md) -- events uitzenden, opdrachten, toetsentabellen, de
   toetsenbalk
6. [Stylesheets](06-stylesheets.md) -- `.nss`, de cascade, delen en stijleigenschappen

## navml: opmaak en de widgetbibliotheek

7. [De taal `.nml`](07-nml-syntax.md) -- een document van boven naar beneden
8. [Componenten](08-components.md) -- opmaak- en Python-helft, `navml build`, mixins
9. [Dialoogvensters en besturingselementen](09-dialogs-and-controls.md) -- een dialoogvenster bouwen, uitvoeren en
   zijn antwoord lezen
10. [Vensters en menu's](10-windows-and-menus.md) -- het bureaublad, vensters, de menubalk, contextmenu's
11. [Widgets vanuit Python](11-widgets-from-python.md) -- aanmaken, wijzigen, binden, verwijderen en sluiten in code
12. [De database](12-database.md) -- modellen, query's en modeldocumenten
13. [Vertaling en tekst van rechts naar links](13-i18n.md) -- `tr`, catalogi, tekst bidi-veilig tekenen

De [widgetshowroom](widgets/README.md) heeft een pagina voor elke gedeelde widget: een afbeelding, de opmaak,
hetzelfde in Python, zijn eigenschappen en toetsen.

## Navigator: de bestandsbeheerder

14. [Navigator van binnen](14-navigator-app.md) -- de applicatie, panelen, opdrachten, instellingen,
    bestandsbewerkingen, stations
15. [Een plugin schrijven](15-plugins.md) -- een plugin van `plugin.toml` tot een geregistreerde opdracht
16. [Testen](16-testing.md) -- een applicatie headless (zonder scherm) uitvoeren en er beweringen over controleren
17. [De editor en de viewer uitbreiden](17-editor-extensions.md) -- editorextensies en hun markeringen, opdrachten
    op de editor, deelvensters naast de tekst, weergeven zoals F3 doet
