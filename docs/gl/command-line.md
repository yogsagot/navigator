# Iniciar Navigator

A orde é `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` e `RIGHT` son os directorios nos que se abren os dous paneis. Con un só, os dous paneis ábrense nel; sen ningún,
ambos se abren no directorio actual. Calquera dos dous pode ser o enderezo dun lugar distinto do disco, como
`sftp://user@host/dir` ou `trash:///`, ou un que engade un [complemento](plugins.md), como `ftp://host/`; vexa
[Lugares distintos do disco](drives.md).

Unha opción dada na liña de ordes vale só para esa sesión. Prevalece sobre a
[configuración](settings.md) e nunca se garda nela.

## Ficheiros e lugares

| Opción | Que fai |
|---|---|
| `-e FILE`, `--edit FILE` | Abre o ficheiro no [editor](editor.md) ao comezo. Pódese dar máis dunha vez para abrir máis ficheiros. Un nome que aínda non existe créase ao gardar |
| `--config PATH` | Le e garda a configuración noutro ficheiro distinto de `~/.config/navigator/navigator.ini` |
| `--database PATH` | Garda os historiais e os marcadores noutro ficheiro distinto de `~/.local/state/navigator/navigator.db` |
| `--version` | Mostra a versión e que copia de Navigator está instalada, e sae |

Os ficheiros que están xunto a `navigator.ini` -- o [menú de usuario e as asociacións de ficheiros](user-menu.md), os
atallos de teclado, as paletas -- non se moven con `--config`: quedan en `~/.config/navigator`.

## Cores e caracteres

| Opción | Que fai |
|---|---|
| `--theme NAME` | Usa outro esquema de cores |
| `--list-themes` | Mostra os nomes dos esquemas de cores e sae |
| `--palette dos` | Mostra cada cor como a mostraba a tarxeta VGA de DOS Navigator, sexa cal for o esquema de cores do propio terminal |
| `--palette terminal` | Deixa as dezaseis cores ao esquema de cores do propio terminal |
| `--reprogram-palette` | Fixa as dezaseis cores do terminal nas de DOS mentres Navigator se executa, para un terminal ao que non se lle poden dar as cores doutro xeito |
| `--colors DEPTH` | Cantas cores mostra o terminal: `mono`, `8`, `16`, `256` ou `truecolor`. `auto` guíase por `$COLORTERM` e `$TERM` |
| `--glyphs SET` | Que caracteres debuxa a fonte do terminal: `ascii` debuxa os marcos con `+` e `-`, `unicode` debuxa caixas, `nerd` engade unha icona xunto a cada nome de ficheiro para unha Nerd Font. `auto` adiviña |
| `--marks LOOK` | Como se ven as caixas de verificación e os botóns de opción: `dos` é `[X]` e `(•)`, `brackets` é `[✓]` e `(●)`, `boxes` non ten corchetes |
| `--charset NAME` | O conxunto de caracteres dun terminal que non é UTF-8, como `koi8-r`, `cp866` ou `iso8859-2`. Sen el úsase o da configuración rexional |
| `--graphics HOW` | Como debuxa o visor unha imaxe: `kitty`, `sixel`, ou `none` para mostrar os seus bytes. Sen el pregúntaselle ao terminal |
| `--no-dim-modal` | Deixa o que hai detrás dunha caixa de diálogo con cor plena, en vez de esmaecido; `--dim-modal` actívao de novo |

[Teclas e cores](customizing.md#cores) ten máis sobre os temas.

## Idioma e dirección

| Opción | Que fai |
|---|---|
| `--language CODE` | O idioma dos rótulos e das mensaxes, como `lv`, `ru`, `ja` ou `en`. Sen ela úsase o *Idioma* da configuración e, se non, `$LANG` |
| `--direction auto` | Espella a pantalla cando o idioma se escribe de dereita a esquerda, como o hebreo ou o árabe. Sen a opción úsase a *Dirección texto* da configuración, que comeza sendo esta |
| `--direction rtl` | Espella a pantalla sexa cal for o idioma, de modo que se le de dereita a esquerda |
| `--direction ltr` | Nunca espella a pantalla |
| `--bidi app` | Navigator dispón por si mesmo o texto de dereita a esquerda antes de envialo. Sen a opción recoñécese o terminal e escóllese o xeito correcto |
| `--bidi words` | Cada palabra de dereita a esquerda envíase invertida, para un terminal como kitty que a volve dar a volta |

As mesmas opcións están na páxina [Interface](settings.md#interface) da configuración.

## Cando algo vai mal

| Opción | Que fai |
|---|---|
| `--on-error dialog` | Un erro inesperado mostra unha caixa cos seus detalles, e pódese continuar |
| `--on-error crash` | Un erro inesperado fai saír Navigator e mostra os seus detalles |

En ambos os casos o erro engádese a `errors.log`, xunto á base de datos: en `~/.local/state/navigator`, ou no
directorio que nomee `--database`. A páxina [Sistema](settings.md#sistema) da configuración ten a mesma escolla.

## Dentro de Navigator

Escribir `nav` na propia liña de ordes de Navigator non inicia unha segunda copia: di que Navigator xa está
en execución e que `Ctrl+O` volve a el.
