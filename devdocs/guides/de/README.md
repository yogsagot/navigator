<!-- source: 224a1c60d88c -->
# Programmieranleitungen

Jede Anleitung hat wenig Prosa und viel Code. Lesen Sie sie beim ersten Mal der Reihe nach: Jede baut auf den
vorherigen auf. Namen verweisen auf die [Bibliotheksreferenz](../../reference/README.md).

## navkit: der Anwendungskern

1. [Überblick](01-overview.md) -- die drei Schichten, das Repository, eine erste Anwendung
2. [Die Ereignisschleife](02-event-loop.md) -- eine asyncio-Schleife, Stapel, Effekte, Frames, Tasks und Threads
3. [Widgets](03-widgets.md) -- Geometrie, Zeichnen, Fokus, Eingabe, der Widget-Baum und sein Lebenszyklus
4. [Reaktive Werte](04-reactive.md) -- `reactive`, `computed`, `effect` und Bindungen
5. [Ereignisse, Befehle und Tasten](05-events-commands-keys.md) -- Ereignisse senden, Befehle, Tastentabellen, die
   Tastenleiste
6. [Stylesheets](06-stylesheets.md) -- `.nss`, die Kaskade, Teile und Stileigenschaften

## navml: Markup und die Widget-Bibliothek

7. [Die Sprache `.nml`](07-nml-syntax.md) -- ein Dokument von oben bis unten
8. [Komponenten](08-components.md) -- Markup- und Python-Hälfte, `navml build`, Mixins
9. [Dialoge und Steuerelemente](09-dialogs-and-controls.md) -- einen Dialog bauen, ausführen und seine Antwort
   lesen
10. [Fenster und Menüs](10-windows-and-menus.md) -- der Desktop, Fenster, die Menüleiste, Kontextmenüs
11. [Widgets aus Python](11-widgets-from-python.md) -- Erzeugen, Ändern, Binden, Entfernen und Schließen im Code
12. [Die Datenbank](12-database.md) -- Modelle, Abfragen und Modelldokumente
13. [Übersetzung und Text von rechts nach links](13-i18n.md) -- `tr`, Kataloge, Text bidi-sicher zeichnen

Die [Widget-Vitrine](widgets/README.md) hat eine Seite für jedes gemeinsame Widget: ein Bild, das Markup, dasselbe in
Python, seine Eigenschaften und Tasten.

## Navigator: der Dateimanager

14. [Navigator von innen](14-navigator-app.md) -- die Anwendung, Panels, Befehle, Einstellungen, Dateioperationen,
    Laufwerke
15. [Ein Plugin schreiben](15-plugins.md) -- ein Plugin von `plugin.toml` bis zum registrierten Befehl
16. [Testen](16-testing.md) -- eine Anwendung headless (ohne Bildschirm) ausführen und Aussagen über sie prüfen
17. [Editor und Betrachter erweitern](17-editor-extensions.md) -- Editor-Erweiterungen und ihre Markierungen, Befehle
    im Editor, Bereiche neben dem Text, Darstellen wie F3
