# Paneis

O xestor de ficheiros mostra dous paneis un ao carón do outro, cada un coa lista dos ficheiros dun directorio. Un deles está activo: ten a barra do cursor, e as ordes actúan sobre os seus ficheiros e adoitan propoñer o directorio do outro panel como lugar onde deixar o resultado.

![Un panel: primeiro os directorios, despois os ficheiros cos seus tamaños, e tres liñas sobre o ficheiro que está baixo o cursor](shots/panel.svg)

## Moverse

| Tecla | Que fai |
|---|---|
| `Tab` | Pasa ao outro panel |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Move o cursor |
| `Enter` | Entra nun directorio ou nun arquivo, executa un programa ou abre un ficheiro |
| `Backspace`, `Ctrl+PgUp` | Vai ao directorio pai |
| `Ctrl+\` | Vai ao directorio raíz |
| `Ctrl+R` | Le o directorio de novo |
| `Alt+Backspace` | Lista os directorios nos que estivo |
| `Alt+=` | Mostra o mesmo directorio no outro panel |
| `Ctrl+U` | Intercambia os dous paneis |

Se escribe letras, van á liña de ordes que hai baixo os paneis; vexa [a liña de ordes](console.md).

Un panel le o seu directorio de novo por si mesmo cando algo cambia nel.

## Vistas

`Ctrl+Y` percorre as tres vistas dun panel:

![Un panel na vista detallada: o nome, o tamaño, os atributos e a data de cada ficheiro en columnas](shots/panel-detailed.svg)

- *Simple*: nomes e tamaños.
- *Detallado*: nomes con tamaño, atributos, propietario e data en columnas. `Alt+K` escolle as columnas.
- *Lista*: só os nomes, en varias columnas.

Nas vistas simple e detallada, `Left` e `Right` desprazan os nomes longos. Na vista detallada, un clic no título dunha columna ordena por esa columna, e un segundo clic inverte a orde.

`Ctrl+H` mostra ou oculta os ficheiros ocultos, e `Alt+I` mostra ou oculta as liñas que hai baixo a lista.

## Ordenación

`Alt+B` escolle a orde dun panel: por nome, extensión, tamaño, hora, atributos, propietario ou tipo, cada unha en calquera dos dous sentidos, ou sen ordenar. Os directorios aparecen antes que os ficheiros.

## Marcar ficheiros

As ordes actúan sobre os ficheiros marcados, ou sobre o ficheiro que está baixo o cursor cando non hai ningún marcado.

| Tecla | Que fai |
|---|---|
| `Ins`, ou `Space` coa liña de ordes baleira | Marca ou desmarca o ficheiro e baixa |
| `Gray +` | Marca os ficheiros que coinciden cunha máscara |
| `Gray -` | Desmarca os ficheiros que coinciden cunha máscara |
| `Gray *` | Inverte as marcas |
| `Ctrl+A` | Marca todo |

Co rato, o botón do medio marca un ficheiro, e arrastrar con el marca todos os ficheiros polos que pasa. `Shift` ou `Ctrl` cun clic esquerdo marca desde o cursor ata o ficheiro no que se fai clic.

As liñas que hai baixo a lista din cantos ficheiros hai marcados e o seu tamaño total.

## Busca rápida

`Ctrl+S` inicia unha busca por nome: escriba as primeiras letras e o cursor vai ao primeiro nome que comeza con elas. `Ctrl+S` outra vez vai ao seguinte. `Esc` remata a busca; calquera outra tecla remátaa e fai o que fai normalmente, de modo que `Enter` entra directamente no directorio atopado.

## Copiar a través do portapapeis

`Ctrl+C` copia o marcado e `Ctrl+X` córtao; `Ctrl+V` noutro directorio pega alí os ficheiros, preguntando como fan [Copiar e mover](file-operations.md#copiar-e-mover). `Esc` esquece os ficheiros. Estas teclas actúan sobre o panel mentres a liña de ordes está baleira.

## O outro lado

O lado que non está activo pode mostrar outra cousa no lugar do panel:

| Tecla | Que mostra |
|---|---|
| `Ctrl+T` | Unha árbore de directorios |
| `Ctrl+Q` | Unha vista rápida do ficheiro que está baixo o cursor |
| `Ctrl+L` | [Información](#o-panel-de-información) sobre o directorio, o disco e o ficheiro que está baixo o cursor |

A mesma tecla devolve o panel. `Ctrl+F1` e `Ctrl+F2` ocultan o lado esquerdo e o dereito, `Ctrl+P` oculta o lado que non está activo, e `Alt+Left` e `Alt+Right` moven a división entre os lados.

`Alt+F12` pasa ás columnas Miller: unha fila de columnas estreitas, unha por cada directorio do camiño, cunha vista previa do que hai baixo o cursor.

![Columnas Miller: o directorio src, o directorio navkit dentro del con widget.py baixo o cursor, e o comezo do texto de widget.py](shots/miller.svg)

## O panel de información

`Ctrl+L` pon a información sobre o panel activo no lugar do outro panel, e `Ctrl+L` outra vez devolve o panel. Segue o panel activo mentres vostede se move:

![O panel de información: o directorio e os seus totais, o ficheiro que está baixo o cursor co seu tipo, tamaño, datas, atributos, propietario e ligazóns, o tamaño do disco, o espazo libre e a etiqueta, e a memoria](shots/info-panel.svg)

- o nome do directorio, e cantos ficheiros contén e o seu tamaño;
- o ficheiro que está baixo o cursor: o seu tipo, tamaño, datas, atributos, propietario, número de ligazóns e inodo. Unha imaxe, un son, un vídeo, un PDF e un programa dan máis datos: o seu tamaño en píxeles, a duración, os fluxos, as páxinas ou as bibliotecas que necesita un programa. O que dan un son ou un vídeo precisa `ffprobe` de FFmpeg;
- o sistema de ficheiros no que está o directorio: o seu tamaño, o espazo libre, e o seu dispositivo ou etiqueta. Nun servidor, o servidor e como se fai a conexión; nun arquivo, o arquivo;
- a memoria do computador, a que aínda poden usar os programas e a que ocupa o propio Navigator;
- o ficheiro de información do directorio, `DirInfo` ou `File_ID.DIZ`, cando hai un.

Cando hai máis do que cabe, `Tab` leva o teclado a el para desprazalo coas frechas, `PgUp` e `PgDn`; a roda do rato tamén o despraza. A páxina [Panel de información](settings.md#panel-de-información) da configuración escolle que liñas se mostran.

## Máis dun xestor de ficheiros

`Ctrl+F3` abre outra xanela do xestor de ficheiros. Vexa [Xanelas](windows.md) para pasar dunha xanela a outra.

## Máscaras de ficheiros

Varias caixas aceptan unha máscara de ficheiros. Unha máscara é un ou máis patróns separados por `;`, onde `*` representa calquera texto e `?` calquera carácter. Un patrón que comeza por `-` exclúe o que coincide con el, e o último patrón que coincide cun nome decide: `*;-*.bak` é todos os ficheiros salvo as copias de seguranza.

## Opcións do panel

`Alt+S`, ou *Panel > Configurar panel*, establece como o panel activo lista os seus ficheiros. As mesmas opcións para todos os paneis novos están na páxina *Predeterminados do panel* da [configuración](settings.md#predeterminados-do-panel).

- *Ordenar por* escolle a orde: por nome, extensión, tamaño, hora, atributos, propietario ou tipo, ou sen ordenar. *Orde inversa* dálle a volta.
- *Tamaño do directorio* calcula o tamaño de cada directorio e móstrao.
- *Ficheiro actual*, *Ficheiros seleccionados*, *Totais* e *Espazo libre* escollen as liñas que se mostran baixo a lista.
- *Realce de ficheiros* colorea os ficheiros segundo o seu tipo.
- *Executables primeiro* e *Arquivos primeiro* listan eses ficheiros antes que os demais.
- *Máscara* limita o panel aos ficheiros que coinciden cunha [máscara](#máscaras-de-ficheiros).

## Filtro

`Alt+Del`, ou *Panel > Selección > Filtro avanzado*, escolle que ficheiros mostra o panel segundo as súas extensións. A caixa lista `*` e unha máscara por cada extensión atopada no directorio.

![A caixa Filtro: unha máscara por cada extensión do directorio, dúas delas marcadas](shots/filter.svg)

- `Space` ou `Ins` marca unha máscara e pasa á seguinte. `+` márcaas todas, `-` ningunha, e `*` inverte as marcas.
- *Mostrar* fai que o panel mostre as máscaras marcadas, ou a que está baixo o cursor cando non hai ningunha marcada.
- *Ocultar* fai que o panel as deixe fóra.
- *Pechar* pecha a caixa. Queda aberta despois de *Mostrar* e *Ocultar*, para que poida seguir escollendo.

Se escolle `*`, móstrase todo de novo.

## Buscar ficheiro

`Alt+F7`, ou *Ficheiro > Buscar*, busca ficheiros polo nome e polo que conteñen.

![A caixa Buscar ficheiro: unha máscara de ficheiros, o texto a buscar, opcións e o ámbito](shots/find-file.svg)

- *Máscara* di que nomes buscar. Unha palabra simple sen `*` nin punto atopa todos os nomes que comezan por ela.
- *Texto a buscar* limita a busca aos ficheiros que conteñen o texto. Déixeo baleiro para buscar só polo nome.

### Opcións

- *Busca avanzada* aplica tamén os límites establecidos co botón *Avanzada*.
- *Distinguir maiúsculas* distingue as maiúsculas das minúsculas no texto.
- *Busca recursiva* busca tamén nos subdirectorios.
- *Palabras completas* salta o texto que forma parte dunha palabra máis longa.
- *Expresión regular* le o texto como unha expresión regular, aplicada a través das liñas.

### Ámbito

- *Todo o disco* busca en todo o disco no que está o panel.
- *Directorio actual* busca no directorio do panel.
- *Todas as unidades* busca en todos os discos.

### Os resultados

Os ficheiros atopados aparecen listados no panel, co título *Buscar:* e a máscara. Pode vilos, editalos, copialos e eliminalos alí como calquera outro ficheiro; a liña baixo o panel di en que directorio está cada un. `Enter` sobre `..` volve ao directorio desde o que buscou.

### Busca avanzada

O botón *Avanzada* establece límites que se aplican mentres *Busca avanzada* está marcada:

- *Data posterior a* e *Data anterior a* limitan os ficheiros pola data en que se cambiaron. As datas escríbense ano-mes-día, como `2026-01-31`.
- *Tamaño maior que* e *Tamaño menor que* límitanos polo tamaño.
- *Tipo* límitaos a executables, ligazóns simbólicas, ficheiros ocultos, ficheiros de só lectura ou ligazóns rotas.

*Limpar todo* quita todos os límites.

### Substituír en ficheiros

`Alt+Shift+F7` abre a mesma caixa cunha liña máis, *Substituír por*. Atopa os ficheiros do mesmo xeito e substitúe o texto en cada un deles.

## Crear un ficheiro de lista

`Alt+L`, ou *Panel > Crear ficheiro de lista*, escribe os nomes dos ficheiros marcados nun ficheiro de texto.

![A caixa Crear ficheiro de lista: o nome da lista, unha acción para cada ficheiro e dúas opcións](shots/make-list.svg)

- *Nome* é o ficheiro que se escribe. Se xa existe, pregúntase se se substitúe ou se se engade ao seu final.
- *Acción*, cando se enche, converte a lista nun script: unha liña por ficheiro, co nome do ficheiro posto no texto que indique. Varias liñas por ficheiro sepáranse con `;`.
- *Gardar as rutas no ficheiro de lista* escribe a ruta completa de cada ficheiro, non só o nome.
- *Decidir as rutas automaticamente* escribe unha ruta só para un ficheiro que non está no mesmo directorio que o ficheiro de lista.

Nunha acción, estes símbolos representan partes do nome de cada ficheiro:

| Vostede escribe | Convértese en |
|---|---|
| `!` | O nome sen a extensión |
| `.!` | A extensión, co seu punto |
| `!\` | O directorio do ficheiro, rematado en `/` |
| `!/` | O directorio do ficheiro, sen o `/` final |
| `!!` | Un `!` |

A unha acción sen ningún destes engádese o nome do ficheiro ao final: `cp` convértese en `cp nome`.

## Seleccionar grupo

`Gray +` marca os ficheiros do panel que coinciden cunha [máscara de ficheiros](#máscaras-de-ficheiros), e `Gray -` desmárcaos. Tamén son *Seleccionar grupo* e *Desmarcar grupo* no menú *Panel*.

![A caixa Seleccionar, cunha máscara de ficheiros e a opción Excepto a máscara](shots/select-group.svg)

*Excepto a máscara* dálle a volta á máscara: márcanse ou desmárcanse os ficheiros que non coinciden con ela.

## Configurar columnas

`Alt+K`, ou *Panel > Configurar columnas*, escolle o que mostra a vista detallada ao carón de cada nome: *Tamaño*, *Atributos*, *Ligazóns*, *Propietario* e *Data*.

![A caixa Configurar columnas, con Tamaño e Data marcados](shots/columns-setup.svg)

- *OK* mostra as columnas marcadas.
- *Breve* mostra só os nomes.
- *Completo* mostra todas as columnas salvo *Ligazóns*.

As columnas coas que comeza un panel novo están na páxina [Columnas](settings.md#columnas) da configuración.

## Buscar duplicados

*Panel > Buscar duplicados* busca baixo o directorio do panel ficheiros co mesmo contido e lístaos no panel, como fai unha busca.

![A caixa Buscar duplicados: unha máscara de ficheiros para imaxes, un tamaño mínimo e Buscar nos subdirectorios marcada](shots/find-duplicates.svg)

- *Máscara* escolle que ficheiros se comparan.
- *Tamaño mínimo* deixa fóra os ficheiros máis pequenos.
- *Buscar nos subdirectorios* busca tamén nos directorios que hai debaixo.

Os grupos que máis espazo desperdician van primeiro, e os ficheiros dun grupo permanecen xuntos sexa cal for a ordenación do panel. Non se marca nada: marque as copias que non quere e bórreas con `F8`. As ligazóns simbólicas sáltanse, e dous nomes ligados con ligazón forte ao mesmo ficheiro non contan como duplicados.

## Orde no panel

`Alt+Y`, ou *Panel > Orde no panel*, executa unha orde do shell no directorio do panel e lista como contido do panel os ficheiros que imprime, un nome de ficheiro por liña. Serve para ordes que responden «que ficheiros?»:

![A caixa Orde no panel con git ls-files --modified escrito](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Unha liña de ordes que comeza por `|` fai o mesmo sen a caixa.

## Historial de directorios

`Alt+BkSp`, ou *Panel > Historial de directorios*, lista os directorios nos que estiveron os paneis, o último primeiro. *Ir a* abre no panel activo o que está baixo o cursor, e *Eliminar entrada* quítao da lista.

![A caixa Historial de directorios: sete directorios, o último visitado primeiro, e os botóns Ir a, Eliminar entrada e Cancelar](shots/directory-history.svg)

## Lembrar un directorio

*Panel > Lembrar para este directorio* garda a orde, a vista e a máscara de ficheiros que mostra agora o panel, e úsaos sempre que un panel estea nese directorio. *Tamén subdirectorios* mostra todos os directorios que hai debaixo do mesmo xeito, salvo se un está lembrado por si mesmo.

*Lista de directorios lembrados* mostra os directorios lembrados. `Enter` vai a un, e `Del` esquéceo.
