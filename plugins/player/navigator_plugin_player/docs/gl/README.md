# Reprodutor

O complemento player reproduce música en segundo plano mentres traballa: seleccione cancións ou directorios enteiros
nun panel e reprodúzaos, e unha pequena xanela mostra a cola. Usa [mpv](https://mpv.io), que debe estar instalado
(paquete `mpv`); sen el, as ordes aparecen en gris e indícano.

## Reprodución

`Utilidades > Complementos > Cola de reprodución`, ou o menú do botón dereito (baixo *Complementos*) dun ficheiro de
son ou dun directorio:

| Orde | Que fai |
|---|---|
| *Reproducir selección* | Reproduce agora os ficheiros seleccionados (ou o que está baixo o cursor), en lugar do que había na cola |
| *Engadir á cola* | Engádeos despois do que hai na cola; reprodúceos se non soa nada |
| *Amosar reprodutor* | Abre a xanela da cola |
| *Parar* | Deixa de reproducir e baleira a cola |

Un directorio reprodúcese enteiro, con todo o que contén. As listas de reprodución (`.m3u`, `.pls`, `.cue`)
reprodúcense como a lista que son.

## O reprodutor

A xanela mostra o que soa, por onde vai, o volume e a cola (`▶` marca a pista que soa). Pechala deixa a música
soando; *Amosar reprodutor* ábrea de novo. As súas teclas:

| Tecla | Que fai |
|---|---|
| `Space` | Pausa, ou volve reproducir |
| `Enter` | Reproduce a pista baixo o cursor |
| `Ctrl+Right` / `Ctrl+Left` | Pista seguinte / anterior |
| `Right` / `Left` | Avanza / retrocede (5 segundos) |
| `Gray +` / `Gray -` | Sobe / baixa o volume |
| `Ins` | Engade á cola a selección do panel |
| `Del` | Quita da cola a pista baixo o cursor |

As mesmas ordes están no menú *Reprodutor* da xanela, e pódense reasignar en
`Opcións > Configuración > Atallos de teclado`.

## Cando Navigator remata

A música detense. Con `stop_on_exit` desactivado segue soando, e o seguinte Navigator retoma a mesma cola.

## Configuración

En `navigator.ini`, baixo `[plugin_player]`:

| Opción | Que fai |
|---|---|
| `enter_plays` | `Enter` sobre un ficheiro de son reprodúceo, en lugar do que indique `extensions.ini` (desactivado ao principio) |
| `stop_on_exit` | A música detense cando Navigator remata (activado ao principio) |
| `mpv_options` | As opcións coas que se inicia mpv (`--no-video` ao principio: só son) |
| `seek_seconds` | Canto avanzan ou retroceden `Left` e `Right` (5) |
