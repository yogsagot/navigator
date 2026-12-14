<!-- source: 224a1c60d88c -->
# Guias de programação

Cada guia tem pouca prosa e muito código. Na primeira vez, leia-os em ordem: cada um se apoia nos anteriores.
Os nomes levam à [referência da biblioteca](../../reference/README.md).

## navkit: o núcleo da aplicação

1. [Visão geral](01-overview.md) -- as três camadas, o repositório, uma primeira aplicação
2. [O loop de eventos](02-event-loop.md) -- um único loop asyncio, lotes, efeitos, quadros, tarefas e threads
3. [Widgets](03-widgets.md) -- geometria, desenho, foco, entrada, a árvore de widgets e seu ciclo de vida
4. [Valores reativos](04-reactive.md) -- `reactive`, `computed`, `effect` e vínculos
5. [Eventos, comandos e teclas](05-events-commands-keys.md) -- emissão de eventos, comandos, tabelas de teclas, a
   barra de teclas
6. [Folhas de estilos](06-stylesheets.md) -- `.nss`, a cascata, partes e propriedades de estilo

## navml: marcação e a biblioteca de widgets

7. [A linguagem `.nml`](07-nml-syntax.md) -- um documento do início ao fim
8. [Componentes](08-components.md) -- metades em marcação e em Python, `navml build`, mixins
9. [Caixas de diálogo e controles](09-dialogs-and-controls.md) -- como montar um diálogo, executá-lo e ler sua resposta
10. [Janelas e menus](10-windows-and-menus.md) -- a área de trabalho, as janelas, a barra de menus, os menus de
    contexto
11. [Widgets pelo Python](11-widgets-from-python.md) -- criar, alterar, vincular, remover e fechar em código
12. [O banco de dados](12-database.md) -- modelos, consultas e documentos de modelo
13. [Tradução e texto da direita para a esquerda](13-i18n.md) -- `tr`, catálogos, como desenhar texto de forma
    segura para bidi

A [vitrine de widgets](widgets/README.md) tem uma página para cada widget compartilhado: uma imagem, a marcação, o
mesmo em Python, suas propriedades e teclas.

## Navigator: o gerenciador de arquivos

14. [Por dentro do Navigator](14-navigator-app.md) -- a aplicação, painéis, comandos, configurações, operações de
    arquivo, unidades
15. [Escrevendo um plugin](15-plugins.md) -- um plugin, do `plugin.toml` até um comando registrado
16. [Testes](16-testing.md) -- executar uma aplicação sem tela (headless) e verificar o resultado
17. [Como estender o editor e o visualizador](17-editor-extensions.md) -- extensões do editor e suas marcas, comandos
    no editor, áreas ao lado do texto, renderização como a do F3
