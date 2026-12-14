<!-- source: 224a1c60d88c -->
# Mga gabay sa programming

Maikli sa paliwanag at mahaba sa code ang bawat gabay. Basahin ang mga ito nang sunud-sunod sa unang pagkakataon:
nakasalalay ang bawat isa sa mga nauna rito. Humahantong ang mga pangalan sa
[sanggunian ng library](../../reference/README.md).

## navkit: ang core ng application

1. [Pangkalahatang-ideya](01-overview.md) -- ang tatlong layer, ang repository, isang unang application
2. [Ang event loop](02-event-loop.md) -- iisang asyncio loop, mga batch, mga effect, mga frame, mga task at thread
3. [Mga widget](03-widgets.md) -- geometry, pag-paint, focus, input, ang puno ng mga widget at ang lifecycle nito
4. [Mga reactive value](04-reactive.md) -- `reactive`, `computed`, `effect` at mga binding
5. [Mga event, utos at key](05-events-commands-keys.md) -- pag-emit ng mga event, mga utos, mga key table, ang key
   bar
6. [Mga stylesheet](06-stylesheets.md) -- `.nss`, ang cascade, mga part at mga style property

## navml: markup at ang widget library

7. [Ang wikang `.nml`](07-nml-syntax.md) -- isang dokumento mula itaas hanggang ibaba
8. [Mga component](08-components.md) -- ang kalahating markup at ang kalahating Python, `navml build`, mga mixin
9. [Mga dialog at control](09-dialogs-and-controls.md) -- pagbuo ng dialog box, pagpapatakbo nito, pagbasa ng
   sagot nito
10. [Mga window at menu](10-windows-and-menus.md) -- ang desktop, mga window, ang menu bar, mga context menu
11. [Mga widget mula sa Python](11-widgets-from-python.md) -- paggawa, pagbabago, pag-bind, pag-alis at pagsasara sa
    code
12. [Ang database](12-database.md) -- mga model, mga query at mga model document
13. [Pagsasalin at tekstong kanan pakaliwa](13-i18n.md) -- `tr`, mga catalogue, pag-paint ng teksto sa paraang ligtas
    sa bidi

May pahina ang [showroom ng mga widget](widgets/README.md) para sa bawat shared na widget: isang larawan, ang markup,
ang katumbas nito sa Python, ang mga property at key nito.

## Navigator: ang file manager

14. [Sa loob ng Navigator](14-navigator-app.md) -- ang application, mga panel, mga utos, mga setting, mga operasyon
    sa file, mga drive
15. [Pagsulat ng plugin](15-plugins.md) -- isang plugin mula sa `plugin.toml` hanggang sa isang nakarehistrong utos
16. [Pagte-test](16-testing.md) -- pagpapatakbo ng application nang headless (walang screen) at pag-assert dito
17. [Pagpapalawak ng editor at viewer](17-editor-extensions.md) -- mga editor extension at ang mga mark nila, mga utos
    sa editor, mga pane sa tabi ng teksto, pag-render gaya ng F3
