# Árbores de directorios

Unha árbore mostra os directorios cos que hai dentro deles sangrados debaixo.

| Tecla | Que fai |
|---|---|
| `Up`, `Down` | Move o cursor |
| `Right` | Abre o directorio e entra nel |
| `Left` | Vai ao directorio no que está |
| `+`, `-` ou `Space` | Abre ou pecha o directorio |
| `*` | Abre todos os directorios |
| `Enter` | Escolle o directorio |
| `Ctrl+S` | Busca: escriba o comezo dun nome; `/` continúa dentro do directorio atopado |

Unha árbore mostra os directorios ocultos cando o panel os mostra (`Ctrl+H`).

## A árbore ao carón dun panel

`Ctrl+T` pon unha árbore no lugar do panel que non está activo. Segue o panel activo, e o panel segueo a ela: ao deixar o cursor sobre un directorio da árbore, ese directorio aparece no panel. Se *Cambio automático de directorio* está desmarcada na páxina [Paneis de ficheiros](settings.md#paneis-de-ficheiros) da configuración, só o fai `Enter`.

![A árbore de directorios no lugar dun panel, coa ruta do directorio e os seus ficheiros contados debaixo](shots/tree-panel.svg)

## Cambiar de directorio

`Alt+T` abre unha árbore nunha caixa para escoller o directorio do panel activo. *MkDir* crea un directorio baixo o cursor, e *Reler* le a árbore de novo.

![A caixa Escoller directorio: a árbore á esquerda co cursor sobre src, e os seus botóns á dereita](shots/change-directory.svg)

## A xanela da árbore

![A xanela Árbore de directorios: os directorios do proxecto, src aberto e baixo o cursor, e o número de ficheiros que contén e o seu tamaño abaixo](shots/tree-window.svg)

*Disco > Árbore de directorios* abre a árbore nunha xanela propia do escritorio, que segue aberta mentres traballa noutro sitio. `Enter` sobre un directorio envía alí o panel activo do xestor de ficheiros activo. A xanela ten o seu propio menú *Árbore*, con *Reler* (`Ctrl+R`), *Busca rápida* (`Ctrl+S`) e *Pechar*; `Esc` tamén a pecha.
