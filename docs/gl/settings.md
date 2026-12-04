# Configuración

*Opcións > Configuración* reúne todos os axustes en quince páxinas. `Ctrl+PgUp` e `Ctrl+PgDn` cambian de páxina; as
entradas de *Opcións > Configuración* e de *Opcións > Xestor de ficheiros* abren a caixa na súa propia páxina. Se
deixa o rato sobre unha opción, aparece unha axuda que explica o que fai.

*OK* aplica os cambios de contado e escríbeos en `navigator.ini`. *Cancelar* descártaos.

![A caixa Configuración na súa páxina Confirmacións, coas lapelas das páxinas na parte superior](shots/settings.svg)

## Sistema

![A caixa Configuración na súa páxina Sistema: as opcións, o directorio temporal, que facer ante un fallo inesperado, o informe de bloqueos e o acceso root](shots/settings-system.svg)

- *Editor interno* e *Visor interno*: `F4` e `F3` usan o editor e o visor propios de Navigator. Se están
  desactivados, executan o programa indicado en `$EDITOR` e `$PAGER`.
- *Usar o portapapeis do sistema*: copia no portapapeis do escritorio e pega desde el. Se está desactivado,
  Navigator garda un portapapeis propio.
- *Mostrar ficheiros ocultos*: un panel novo mostra os ficheiros ocultos. `Ctrl+H` cambia isto nun só panel.
- *Sincronizar tras copiar*: cada ficheiro copiado escríbese no disco antes de darse por feito.
- *Usar o terminal interno*: `Ctrl+O` mostra a consola dentro de Navigator. Se está desactivado, entrega todo o
  terminal ao shell.
- *Xanelas de orde ampliadas* e *Xanelas de orde modais*: como se abre unha orde executada nunha xanela propia.
- *Directorio temporal*: onde van os ficheiros temporais. Baleiro significa `$TMPDIR`.
- *Fallos inesperados*: un erro inesperado ou ben mostra unha mensaxe cos seus detalles, ou ben pecha Navigator e
  imprímeos.
- *Informar dun bloqueo tras*: cantos segundos pode Navigator deixar de responder antes de que se escriba o motivo
  en `errors.log`.
- *Acceso root*: como se pode repetir como root un paso para o que se denegou o permiso: mediante `sudo`, mediante
  `pkexec` ou nunca.
- *Manter root aberto*: cantos minutos queda aberto o acceso root despois do seu último uso. Consulte
  [Traballar como root](as-root.md).

## Arranque

![A caixa Configuración na súa páxina Arranque: as opcións de inicio e de peche](shots/settings-startup.svg)

- *Executar o menú de usuario*: o menú de usuario (`F2`) ábrese cando se inicia Navigator.
- *Limpar o historial*: as entradas do historial que non están fixadas elimínanse en cada inicio.
- *Saír tras unha hora inactivo*: Navigator péchase tras unha hora sen ningunha tecla nin clic.
- *Gardar o escritorio automaticamente*: as xanelas gárdanse ao saír e recupéranse no inicio seguinte.
- *Conservar o directorio*: o panel activo mantén o seu directorio despois dunha orde e nun escritorio restaurado.

## Interface

![A caixa Configuración na súa páxina Interface: as opcións da pantalla, o tamaño do historial e o atraso da axuda, e o idioma, as cores, os glifos, as marcas, a dirección, as lapelas e a barra de xanelas](shots/settings-interface.svg)

- *Reloxo*, *Ocultar a barra de menú*, *Ocultar a liña de estado*: o reloxo na barra de menú, a propia barra de
  menú ata `F10` e a barra de teclas da liña inferior.
- *ESC para a pantalla de usuario*: `Esc` cunha liña de ordes baleira mostra a consola ata a tecla seguinte.
- *Ocultar a liña de ordes* e *Ocultar a liña de ordes automaticamente*: oculta a liña de ordes sempre, ou mentres
  estea baleira.
- *Cursor de bloque*: un cursor de bloque na liña de ordes.
- *Posición do editor* e *Posición do visor*: un ficheiro volve abrirse na xanela e no lugar en que se deixou.
- *Historial de edición*, *Historial de vista*, *Rexistrar directorios*: conservan as listas que amosan `Alt+PgUp`,
  `Alt+PgDn` e `Alt+Backspace`.
- *Lonx. historial*: cantas entradas garda cada lista do historial.
- *Atraso axuda (ms)*: canto tempo debe repousar o rato antes de que apareza unha axuda; 0 para ningunha.
- *Idioma*: o idioma dos rótulos e das mensaxes.
- *Cores*: cantas cores se envían ao terminal.
- *Glifos*: que caracteres se supón que ten a fonte do terminal: ASCII simple, Unicode ou as iconas dunha Nerd
  Font.
- *Atenuar tras os diálogos*: o que está detrás dunha caixa de diálogo píntase atenuado.
- *Marcas*: como se debuxan as caixas de verificación e os botóns de opción.
- *Dirección texto*: de esquerda a dereita, de dereita a esquerda, ou segundo le o idioma.
- *Lapelas axustes*: onde mostra esta caixa as súas lapelas.
- *Barra fiestras*: se as xanelas abertas aparecen na barra de menú, polo número ou cos seus títulos.

## Confirmacións

Cada caixa fai que Navigator pregunte antes da acción: borrar un ficheiro, borrar varios, borrar un directorio que
non está baleiro, borrar ficheiros de só lectura, crear un directorio que nomea unha copia, arrastrar e soltar,
saír, gardar no editor, eliminar un marcador e pechar unha xanela de orde cuxa orde aínda se está a executar.

## Protectores

![A caixa Configuración na súa páxina Protectores: os protectores de pantalla seleccionados e dispoñibles, e o tempo antes de que comece un](shots/settings-savers.svg)

Un protector de pantalla toma o control da pantalla tras un tempo sen ningunha tecla nin clic.

- Os *Seleccionados* van turnándose. *Engadir* move un desde os *Dispoñibles*, e *Quitar* retírao.
- *Hora* é canto hai que esperar, ou *Nunca*.
- *Usar o rato para chamalo*: mover o punteiro á esquina superior dereita inicia un protector de contado; mentres
  está na esquina inferior dereita non se inicia ningún.

## País

![A caixa Configuración na súa páxina País: o formato da data, a hora, o primeiro día da semana, o calendario e un exemplo](shots/settings-country.svg)

- *Formato data*: a orde en que se escriben as datas, ou *Personalizado* co formato escrito na liña *Formato
  propio*.
- *Hora*: un reloxo de 12 ou de 24 horas.
- *Semana comeza*: o primeiro día da semana nos calendarios.
- *Tipo de calendario* e *Vista calendario*: que calendario mostra a xanela Calendario, e se aparece xunto ao
  gregoriano.

*Exemplo* mostra unha data e unha hora escritas como se escolleu.

## Editor/Visor

![A caixa Configuración na súa páxina Editor/Visor: as opcións do editor, as do visor, as marxes, o tamaño do tabulador, o divisor de liña e a codificación de reserva](shots/settings-editor-viewer.svg)

Co que comeza unha xanela nova de editor ou de visor. A maioría das opcións do editor pódense cambiar para unha
soa xanela desde o seu menú *Opcións*.

Opcións do editor:

- *Crear copias de seguranza*: ao gardar con `F2`, o ficheiro antigo consérvase como `NOME.bak`.
- *Backspace quita sangría*: `Backspace` nos brancos iniciais retrocede ata a sangría dunha liña superior.
- *Parénteses automáticos*: ao escribir `(`, `{` ou `[` escríbese tamén o seu par.
- *Sangría automática*: `Enter` sangra a liña nova como a de enriba.
- *Axuste automático* e *Xustificar ao axustar*: unha liña escrita máis alá da marxe dereita axústase, e a liña que
  queda atrás ensánchase ata a marxe.
- *Bloques verticais*: os bloques márcanse como columnas.
- *Enchido óptimo*: os brancos que chegan a un tabulador escríbense como un tabulador.
- *Realzar liña* e *Realzar columna*: realzan a liña e a columna do cursor.
- *Bloques persistentes*: o bloque queda marcado cando se move o cursor. *Sobrescribir bloques*, co anterior
  desactivado: escribir e pegar substitúen o bloque.
- *Bloquear ficheiro*: o editor mantén sobre o seu ficheiro un bloqueo que outros programas poden ver.
- *Tecla Tab insire tabulacións*: `Tab` insire un carácter de tabulación, non espazos.
- *Números de liña*: as liñas numéranse á esquerda.
- *Servidor de linguaxe*: un editor novo abre o seu texto no [servidor de linguaxe](editor.md#servidores-de-linguaxe) que
  `lsp.ini` lle asigna. Desactivado por defecto, xa que inicia un programa.
- *Faixa de opcións*: o marco inferior mostra as opcións da xanela, e un clic cambia unha.

Opcións do visor: *Modo hex* abre os ficheiros en hexadecimal, *Axustar liñas* axusta as liñas longas, e *Faixa de
opcións* é como a do editor.

- *Marxe esquerda*, *Marxe dereita*, *Parágrafo*: as marxes para o [formato de parágrafos](editor.md#marxes).
- *Tamaño tab*: o ancho dun tabulador.
- *Divisor de liña (editor)*: o fin de liña que se lle dá a un ficheiro novo.
- *Codificación de reserva*: como le o editor un ficheiro cando non é UTF-8.

## Tipos de visor

![A caixa Configuración na súa páxina Tipos de visor: cada clase de ficheiro que F3 mostra de maneira especial, cunha caixa para activala e as súas máscaras de ficheiros](shots/settings-viewer-types.svg)

Que ficheiros mostra `F3` como algo distinto do seu texto: Markdown, reStructuredText e HTML como unha páxina, PDF
como o seu texto, as imaxes como imaxes, CSV e TSV como unha táboa, e os ficheiros estruturados (JSON, YAML, TOML,
XML) como unha árbore. Cada un ten unha caixa para activalo e unha liña de [máscaras de ficheiros](panels.md#máscaras-de-ficheiros)
que di a que ficheiros se aplica. *Bases de datos SQLite* é a máscara dos ficheiros que se abren como base de
datos.

## Paneis de ficheiros

![A caixa Configuración na súa páxina Paneis de ficheiros: as opcións de comportamento e de visualización dos paneis, o botón dereito e lembrar os axustes do directorio](shots/settings-file-manager.svg)

Comportamento:

- *Cambio automático de directorio*: o panel segue o cursor na árbore que ten ao lado.
- *Arrastrar-e-soltar columnas*: pódense arrastrar ficheiros fóra dun panel co rato.
- *Pitido tras copiar*: soa a campá do terminal cando remata unha copia.
- *INTRO abre arquivos*: `Enter` sobre un arquivo entra nel como se fose un directorio.
- *INTRO monta imaxes de disco*: `Enter` sobre un ficheiro `.iso` ou `.img` móntao e ábreo.
- *ESPAZO cambia a selección*, *SUPR borra ficheiros*, *Retroceso - directorio superior*: estas teclas actúan
  sobre o panel mentres a liña de ordes está baleira.
- *Usar as teclas ←/→*: as frechas, `Home` e `End` editan unha liña de ordes que ten texto. Desactivado, fano con
  `Shift`.
- *Actualizar paneis automát.*: un panel volve ler o seu directorio cando cambia no disco.
- *F8 move á Papeleira*: `F8` move os ficheiros á Papeleira en lugar de borralos.
- *Outros ficheiros ao escritorio*: `Enter` sobre un ficheiro sen programa asignado ábreo na aplicación do
  escritorio.
- *Volver á última posición*: ao volver a un directorio, o cursor queda onde se deixou.
- *Ancho da columna Miller*: o ancho dunha columna na vista Miller.

Visualización:

- *Títulos de columna*: unha fila de cabeceira sobre as columnas.
- *Divisor de información*: unha liña sobre os totais baixo a lista.
- *Carácter de marca* e *Signo marca*: un ficheiro marcado sinálase cun signo, e cal é.
- *Liña de destino da ligazón*: unha liña baixo o panel mostra a onde apunta unha ligazón simbólica.
- *Marcas de opción*: o marco inferior mostra as opcións do panel, e un clic cambia unha.
- *Estado de Git*: nunha árbore de traballo de git, o estado de cada ficheiro e a rama no título.

*Botón dereito* escolle o que fai o botón dereito do rato nun panel: abrir o menú contextual, ou marcar ficheiros.
*Lembrar axustes do directorio* escolle que directorios conservan a súa propia orde, vista, columnas e máscara de
ficheiros.

## Panel de información

![A caixa Configuración na súa páxina Panel de información: as liñas que mostra o panel de información, todas marcadas](shots/settings-drive-info.svg)

Que liñas mostra o panel de información (`Ctrl+L`): o nome do directorio, os seus totais, o ficheiro baixo o
cursor, os detalles do medio, o tamaño, o espazo libre e a etiqueta do volume, a memoria da máquina e o ficheiro
de información do directorio.

## Predeterminados do panel

![A caixa Configuración na súa páxina Predeterminados do panel: a orde, as liñas baixo a lista, o panel esquerdo e o modo do panel](shots/settings-panel-defaults.svg)

Como comezan os paneis dun xestor de ficheiros novo.

- *Ordenar por* e *Orde inversa*: a orde na que se listan os ficheiros.
- *Tamaño do directorio*: o tamaño de cada directorio cóntase e móstrase.
- *Ficheiro actual*, *Ficheiros seleccionados*, *Totais*, *Espazo libre*: as liñas baixo a lista.
- *Realce de ficheiros*: os ficheiros coloréanse segundo o seu tipo.
- *Executables primeiro* e *Arquivos primeiro*: eses ficheiros lístanse antes que os demais.
- *O panel esquerdo no novo xestor será*: un panel de ficheiros, o panel de información, unha árbore ou nada.
- *Modo panel*: a vista simple, detallada ou de lista.

## Columnas

![A caixa Configuración na súa páxina Columnas: as columnas para o disco, para unha busca de ficheiros e para un arquivo](shots/settings-column-defaults.svg)

Que columnas mostra un panel na súa vista detallada, establecidas á parte para tres clases de listaxe. `Alt+K`
cámbiaas para un só panel; consulte [Configuración das columnas](panels.md#configurar-columnas).

- *Disco*: un directorio no disco ou nun servidor. As columnas son *Tamaño*, *Atributos*, *Ligazóns* (cantos
  nomes ten o ficheiro), *Propietario* e *Data*.
- *Busca*: a listaxe coa que [Buscar ficheiro](panels.md#buscar-ficheiro) enche un panel. As mesmas columnas.
- *Arquivos*: dentro dun arquivo. *Tamaño orixinal*, *Tamaño compr.*, *Taxa* (canto se comprimiu), *Atributos*,
  *Propietario* e *Data*.

## Realce

![A caixa Configuración na súa páxina Realce: as máscaras de ficheiros dos cinco grupos que colorean os paneis](shots/settings-highlight-groups.svg)

As [máscaras de ficheiros](panels.md#máscaras-de-ficheiros) dos cinco grupos que colorean os paneis: *Imaxes*, *Audio e
vídeo*, *Documentos*, *Código fonte* e *Temporais*. Un ficheiro que coincide coa máscara dun grupo lístase coa cor
dese grupo mentres *Realce de ficheiros* estea marcado para o panel. As cores en si son as do tema, e cámbianse en
*Opcións > Cores* ([Cores](customizing.md#cores)).

Estes grupos colorean os nomes nos paneis; as cores do texto dentro dun ficheiro no visor e no editor
establécense en `highlight.ini` ([Realce da sintaxe](editor.md#realce-de-sintaxe)).

## Comunicacións

![A caixa Configuración na súa páxina Comunicacións: os tempos das conexións, os ficheiros traídos, a integración co escritorio, as opcións de ssh e as notificacións](shots/settings-remote.svg)

- *Keep-alive cada*: cada canto se envía unha mensaxe para manter aberta a conexión cun servidor.
- *A conexión agarda*: canto hai que esperar a que un servidor responda.
- *Pechar inactiva tras*: canto tempo queda aberta unha conexión sen usar.
- *Buscar cambios cada*: cada canto se comproba se cambiou o directorio dun servidor.
- *Un ficheiro traído que un programa cambiou volve*: se ese ficheiro se envía de novo: despois de preguntar,
  sempre ou nunca.
- *Integración co escritorio*: os servizos de que escritorio se usan para volumes, ligazóns e abrir ficheiros.
- *Opcións de ssh do shell remoto*: palabras engadidas á orde `ssh` de cada shell remoto.
- *Notificar cando remate unha operación longa*: como se avisa ao escritorio de que unha operación longa rematou
  mentres o terminal estaba en segundo plano.

## Ferramentas

![A caixa Configuración na súa páxina Ferramentas: os ficheiros de identidade de age, e cada canto len a lista de procesos, os servizos e o monitor do sistema](shots/settings-tools.svg)

- *Ficheiros de identidade de age*: os ficheiros de claves con que descifra `age`.
- *A lista de procesos le cada*, *Servizos le cada*, *O monitor do sistema le cada*: cada canto se actualizan esas
  xanelas.
- *Xestor de servizos*: con que xestor de servizos fala a xanela Servizos.
- *Liñas do xornal en F3*: canto do rexistro dun servizo mostra `F3` ao abrilo.
