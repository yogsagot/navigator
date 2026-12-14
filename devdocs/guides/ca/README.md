<!-- source: 224a1c60d88c -->
# Guies de programació

Cada guia té poca prosa i molt de codi. La primera vegada llegiu-les en ordre: cadascuna parteix de les anteriors.
Els noms enllacen a la [referència de la biblioteca](../../reference/README.md).

## navkit: el nucli de l'aplicació

1. [Visió general](01-overview.md) -- les tres capes, el repositori, una primera aplicació
2. [El bucle d'esdeveniments](02-event-loop.md) -- un sol bucle asyncio, lots, efectes, fotogrames, tasques i fils
3. [Ginys](03-widgets.md) -- geometria, pintat, focus, entrada, l'arbre de ginys i el seu cicle de vida
4. [Valors reactius](04-reactive.md) -- `reactive`, `computed`, `effect` i les vinculacions
5. [Esdeveniments, ordres i tecles](05-events-commands-keys.md) -- emetre esdeveniments, ordres, taules de tecles, la barra de tecles
6. [Fulls d'estils](06-stylesheets.md) -- `.nss`, la cascada, les parts i les propietats d'estil

## navml: el marcatge i la biblioteca de ginys

7. [El llenguatge `.nml`](07-nml-syntax.md) -- un document de dalt a baix
8. [Components](08-components.md) -- les meitats de marcatge i de Python, `navml build`, els mixins
9. [Quadres de diàleg i controls](09-dialogs-and-controls.md) -- construir un diàleg, executar-lo, llegir-ne la resposta
10. [Finestres i menús](10-windows-and-menus.md) -- l'escriptori, les finestres, la barra de menús, els menús contextuals
11. [Ginys des de Python](11-widgets-from-python.md) -- crear, canviar, vincular, treure i tancar des del codi
12. [La base de dades](12-database.md) -- models, consultes i documents de model
13. [Traducció i text de dreta a esquerra](13-i18n.md) -- `tr`, els catàlegs, pintar text de manera segura per a la bidireccionalitat

L'[aparador de ginys](widgets/README.md) té una pàgina per a cada giny compartit: una imatge, el marcatge, el mateix en
Python, les seves propietats i tecles.

## Navigator: el gestor de fitxers

14. [Per dins de Navigator](14-navigator-app.md) -- l'aplicació, els plafons, les ordres, la configuració, les operacions de fitxers, les unitats
15. [Escriure un connector](15-plugins.md) -- un connector des del `plugin.toml` fins a una ordre registrada
16. [Proves](16-testing.md) -- executar una aplicació sense pantalla i comprovar-ne el resultat
17. [Ampliar l'editor i el visualitzador](17-editor-extensions.md) -- les extensions de l'editor i les seves marques, les
    ordres sobre l'editor, els panells al costat del text, la representació com fa F3
