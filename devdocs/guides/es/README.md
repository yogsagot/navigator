<!-- source: 224a1c60d88c -->
# Guías de programación

Cada guía tiene poca prosa y mucho código. La primera vez, léalas en orden: cada una se apoya en las anteriores.
Los nombres enlazan con la [referencia de la biblioteca](../../reference/README.md).

## navkit: el núcleo de la aplicación

1. [Descripción general](01-overview.md) -- las tres capas, el repositorio, una primera aplicación
2. [El bucle de eventos](02-event-loop.md) -- un único bucle de asyncio, lotes, efectos, fotogramas, tareas e hilos
3. [Widgets](03-widgets.md) -- geometría, pintado, foco, entrada, el árbol de widgets y su ciclo de vida
4. [Valores reactivos](04-reactive.md) -- `reactive`, `computed`, `effect` y los enlaces
5. [Eventos, comandos y teclas](05-events-commands-keys.md) -- emitir eventos, comandos, tablas de teclas, la barra
   de teclas
6. [Hojas de estilos](06-stylesheets.md) -- `.nss`, la cascada, las partes y las propiedades de estilo

## navml: el marcado y la biblioteca de widgets

7. [El lenguaje `.nml`](07-nml-syntax.md) -- un documento de principio a fin
8. [Componentes](08-components.md) -- las mitades de marcado y de Python, `navml build`, los mixins
9. [Cuadros de diálogo y controles](09-dialogs-and-controls.md) -- construir un diálogo, ejecutarlo y leer su
   respuesta
10. [Ventanas y menús](10-windows-and-menus.md) -- el escritorio, las ventanas, la barra de menús, los menús
    contextuales
11. [Widgets desde Python](11-widgets-from-python.md) -- crear, cambiar, enlazar, quitar y cerrar desde el código
12. [La base de datos](12-database.md) -- modelos, consultas y documentos de modelo
13. [Traducción y texto de derecha a izquierda](13-i18n.md) -- `tr`, los catálogos, pintar texto de forma segura
    para bidi

El [escaparate de widgets](widgets/README.md) tiene una página para cada widget compartido: una imagen, el marcado,
lo mismo en Python, sus propiedades y sus teclas.

## Navigator: el gestor de archivos

14. [Por dentro de Navigator](14-navigator-app.md) -- la aplicación, los paneles, los comandos, los ajustes, las
    operaciones de archivos, las unidades
15. [Escribir un complemento](15-plugins.md) -- un complemento desde `plugin.toml` hasta un comando registrado
16. [Pruebas](16-testing.md) -- ejecutar una aplicación sin pantalla (headless) y comprobar su resultado
17. [Ampliar el editor y el visor](17-editor-extensions.md) -- las extensiones del editor y sus marcas, los comandos
    sobre el editor, los paneles junto al texto, renderizar como lo hace F3
