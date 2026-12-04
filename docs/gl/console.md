# A liña de ordes e a consola

Baixo os paneis hai unha liña de ordes, e detrás das xanelas hai unha consola: un terminal no que se executa o seu shell.

## A liña de ordes

Todo o que escriba mentres un panel ten o teclado vai á liña de ordes. `Enter` executa a orde no shell, no directorio
do panel activo, e a saída aparece na consola.

![A liña de ordes con «cat s» escrito e a lista dos dous nomes que o completan](shots/completion.svg)

| Tecla | Que fai |
|---|---|
| `Enter` | Executar a orde |
| `Ctrl+Enter` | Poñer na liña o nome do ficheiro que está baixo o cursor |
| `Ctrl+E`, `Ctrl+X` | Recuperar a orde anterior e a seguinte |
| `Tab` | Completar a palabra que se está a escribir, cando a liña ten texto |
| `Esc` | Borrar a liña |

Mentres a liña ten texto, `Left`, `Right`, `Home` e `End` edítana. `Enter` sobre un programa dun panel execútao.

Despois dunha orde os paneis len de novo os seus directorios, e o panel activo segue o shell se a orde cambiou
de directorio.

## A consola

`Ctrl+O` oculta as xanelas e mostra a consola; `Ctrl+O` outra vez devolve as xanelas. Mentres as xanelas están
ocultas, as teclas van ao shell, ou ao programa que se execute nel.

![A consola: dúas ordes escritas no indicador do shell, ls -l e git status --short, coa súa saída, e a liña de ordes abaixo](shots/console.svg)

`Shift+PgUp` e `Shift+PgDn` desprázanse polo que a consola mostrou antes, e `Shift+Up` e `Shift+Down`
desprázanse unha liña.

Mentres un programa se executa na consola, recibe todas as teclas, `F1` e `F10` incluídas; saia primeiro do
programa á súa maneira.

## Unha orde nunha xanela

Unha orde pode executarse nunha xanela propia, xunto aos paneis, en vez de na consola. Comece a liña de ordes
con `&`, ou prema `Shift+Enter` en lugar de `Enter`.

![Un shell remoto nunha xanela co título ssh backup@files.example.org: a benvida do servidor e unha orde df coa súa saída](shots/command-window.svg)

O programa da xanela recibe todas as teclas excepto as que levan outra xanela ao primeiro plano. Cando remata, a xanela
conserva a súa saída e o seu título di como acabou; `Esc` ou `Enter` péchaa. Se se pecha a xanela mentres o
programa se executa, o programa remata.

*Utilidades > Shell remoto* abre nunha xanela así un shell nun servidor, nun contedor ou nun dispositivo.

## Executar unha orde

*Ficheiro > Executar orde do SO* pide unha orde nunha liña que comparte o historial da liña de ordes.

- *Nunha xanela* execútaa nunha xanela propia, non na consola.
- *Ampliada* abre esa xanela sobre todo o escritorio.
- *Modal* mantén o teclado nesa xanela ata que se peche.

## Historial de ordes

`Alt+F8`, ou *Utilidades > Historial de ordes*, lista as ordes que escribiu, coa máis recente ao final.

![A caixa Historial de ordes: seis ordes, a primeira marcada como conservada, e os botóns Executar, Quitar, Editar, Matar e Cancelar](shots/command-history.svg)

- *Executar*, ou `Enter`, executa a orde que está baixo o cursor.
- *Quitar* ponna na liña de ordes sen executala.
- *Editar* cámbiaa nunha caixa; a orde cambiada pasa a ser a máis recente.
- *Matar*, ou `Del`, elimínaa do historial.

O que se escribe na lista vai á liña *Filtro* que está enriba, e a lista mostra só as ordes que conteñen o texto, sen distinguir maiúsculas; `Esc` bórrao, e a *X* que está ao lado tamén.

*Utilidades > Busca difusa no historial*, `Alt+Shift+F8`, busca con `fzf` nas ordes escritas aquí e no shell.

## Historiais de ficheiros

`Alt+PgDn` lista os ficheiros vistos antes e `Alt+PgUp` os ficheiros editados antes; son *Historial de visualización* e
*Historial de edición* no menú *Utilidades*. *Abrir* abre de novo o ficheiro que está baixo o cursor, e *Eliminar entrada*
quítao da lista.
