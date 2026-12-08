<!-- source: a9fdce2f5141 -->
# Guías de programación

Cada guía ten pouca prosa e moito código. A primeira vez, léaas en orde: cada unha apóiase nas anteriores.
Os nomes ligan coa [referencia da biblioteca](../../reference/README.md).

## navkit: o núcleo da aplicación

1. [Visión xeral](01-overview.md) -- as tres capas, o repositorio, unha primeira aplicación
2. [O bucle de eventos](02-event-loop.md) -- un só bucle asyncio, lotes, efectos, fotogramas, tarefas e fíos
3. [Widgets](03-widgets.md) -- xeometría, pintado, foco, entrada, a árbore de widgets e o seu ciclo de vida
4. [Valores reactivos](04-reactive.md) -- `reactive`, `computed`, `effect` e as vinculacións
5. [Eventos, ordes e teclas](05-events-commands-keys.md) -- emitir eventos, ordes, táboas de teclas, a barra de
   teclas
6. [Follas de estilos](06-stylesheets.md) -- `.nss`, a cascada, as partes e as propiedades de estilo

## navml: o marcado e a biblioteca de widgets

7. [A linguaxe `.nml`](07-nml-syntax.md) -- un documento de principio a fin
8. [Compoñentes](08-components.md) -- as metades de marcado e de Python, `navml build`, os mixins
9. [Caixas de diálogo e controis](09-dialogs-and-controls.md) -- construír unha caixa de diálogo, executala e ler a
   súa resposta
10. [Xanelas e menús](10-windows-and-menus.md) -- o escritorio, as xanelas, a barra de menú, os menús contextuais
11. [Widgets desde Python](11-widgets-from-python.md) -- crear, cambiar, vincular, eliminar e pechar desde o código
12. [A base de datos](12-database.md) -- modelos, consultas e documentos de modelo
13. [Tradución e texto de dereita a esquerda](13-i18n.md) -- `tr`, os catálogos, pintar texto de xeito seguro para
   bidi

## Navigator: o xestor de ficheiros

14. [Navigator por dentro](14-navigator-app.md) -- a aplicación, os paneis, as ordes, a configuración, as operacións
   con ficheiros, as unidades
15. [Escribir un complemento](15-plugins.md) -- un complemento desde `plugin.toml` ata unha orde rexistrada
16. [Probas](16-testing.md) -- executar unha aplicación sen pantalla (headless) e comprobar o resultado
