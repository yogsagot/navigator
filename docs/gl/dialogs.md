# Caixas de diálogo

Unha caixa de diálogo ten o teclado ata que a pecha.

## Teclas nunha caixa de diálogo

| Tecla | Que fai |
|---|---|
| `Tab`, `Shift+Tab` | Pasa ao control seguinte ou ao anterior |
| `Alt` e unha letra resaltada | Vai ao control con esa letra |
| `Enter` | Preme o botón predeterminado, o marcado con frechas |
| `Esc` | Pecha a caixa sen facer nada |
| `Space` | Marca unha caixa, ou escolle un botón de opción |
| `Down` nunha liña cun `↓` ao carón | Abre o historial da liña |
| `F1` | Mostra a axuda desta caixa |

Nunha lista de historial, `Enter` toma unha entrada e `Del` esquécea.

## Escoller un ficheiro

Varias ordes piden un ficheiro coa mesma caixa: o nome nunha liña, e debaixo os ficheiros e os directorios do lugar que se está mirando.

![A caixa Abrir ficheiro: unha liña para o nome, os directorios á esquerda e os ficheiros á dereita](shots/file-dialog.svg)

- *Nome* é o nome do ficheiro. Pode escribir unha ruta completa. Un nome con `*` ou `?`, ou o nome dun directorio, lista eses ficheiros en lugar de escoller un.
- *Ficheiros* lista os ficheiros que coinciden. Se escribe letras alí, atopa un nome que comeza por elas.
- *Directorios* lista os directorios; `Enter` sobre un entra nel.
- O panel de abaixo mostra a ruta, e o tamaño e a data do ficheiro que está baixo o cursor.
- *OK*, ou `Enter` sobre un ficheiro, escóllea.

`Left` e `Right` pasan das listas aos botóns.
