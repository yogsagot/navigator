# Operacións con ficheiros

Copiar, mover, ligar, dividir e codificar actúan sobre o marcado: os ficheiros marcados do panel activo, ou o
ficheiro baixo o cursor cando non hai ningún marcado. A maioría deles abren co directorio do outro panel como lugar
onde deixar o resultado.

## Copiar e mover

`F5` copia o marcado e `F6` renomea ou move. Ambas abren a mesma caixa: unha liña que di o destino, os modos de
copia e catro opcións.

![A caixa Copiar: destino da copia, que facer cos ficheiros que xa existen e catro opcións](shots/copy.svg)

### Destino

O que escribe na liña decide o que ocorre:

| Vostede escribe | Que significa |
|---|---|
| Un directorio que existe, ou un nome que remata en `/` | Os ficheiros van a ese directorio |
| Un nome con `*` ou `?` | Cada ficheiro renómease con esa máscara, no sitio onde vai |
| Calquera outro nome, con un ficheiro marcado | O novo nome do ficheiro |
| Calquera outro nome, con varios ficheiros marcados | Un directorio que se crea e onde se copia |

Unha máscara aplícase por separado ao nome e á extensión: `*.bak` dá a todos os ficheiros a extensión `bak`. Unha
máscara sen punto cobre o nome enteiro, polo que `*` mantén cada nome tal como está.

`F10`, ou o botón *Árbore*, escolle o directorio nunha árbore. `Down` na liña abre o historial dos lugares onde
copiou antes.

### Que facer cos ficheiros que xa existen

| Modo | Que fai |
|---|---|
| *Sobrescribir todos os existentes* | Substitúeos sen preguntar |
| *Engadir a todos os existentes* | Engade cada ficheiro ao final do que xa está alí |
| *Preguntar antes de sobrescribir* | Pregunta por cada un. A resposta pode valer para todos os restantes |
| *Omitir todos os existentes* | Déixaos como están e copia os demais |
| *Actualizar os vellos* | Substitúe un ficheiro só cando o que se copia é máis novo |

Cando pregunta, *Renomear* permite darlle outro nome á copia en vez de substituír.

### Opcións

- *Comprobar o espazo libre* detén a copia antes de comezar cando o destino non ten sitio abondo.
- *Conservar atributos* mantén nas copias os permisos, o propietario e as datas. O que non se puido manter
  indícase; a copia en si realízase igualmente.
- *Seguir ligazóns* copia aquilo a que apunta unha ligazón, non a ligazón mesma.
- *Eliminar a orixe* borra os orixinais unha vez copiados, co que a copia pasa a ser un movemento.

O modo e as opcións lémbranse ata que saia de Navigator.

### Mentres se executa

A caixa de progreso mostra a velocidade e o tempo que falta. *Fondo* manda a copia ao segundo plano para que poida
seguir traballando: na barra de menú aparece unha porcentaxe, e un clic nela devolve a caixa. Se a copia ten unha
pregunta mentres está en segundo plano, a porcentaxe mostra un `?` e agarda por vostede. *Parar* pregunta antes de
abandonar a copia.

Os ficheiros copiados perden a marca; os omitidos consérvana.

`Ctrl+Z` desfai a copia; vexa [Desfacer](#desfacer).

## Crear un directorio

`F7` crea un directorio no panel activo. Escriba unha ruta como `a/b/c` para crear todos os directorios do
camiño, ou varios nomes separados por `;` para crear varios.

![A caixa Crear directorio, cunha liña para o nome](shots/make-directory.svg)

## Renomeado rápido

`Shift+F6`, ou *Ficheiro > Ferramentas de renomeado > Renomeado rápido*, pide nunha caixa pequena o novo nome do
ficheiro baixo o cursor. Renomea un ficheiro onde está; para movelo, ou para renomear varios cunha máscara, use
`F6`.

## Renomeado múltiple

`Alt+A`, ou *Ficheiro > Ferramentas de renomeado > Renomeado múltiple*, renomea os ficheiros marcados cun só
patrón. A lista da metade inferior mostra cada novo nome antes de facer nada, e a liña que hai debaixo di o que
falla cando un nome non se pode usar: un nome baleiro, un nome con `/`, dous ficheiros co mesmo nome ou un nome que
xa está ocupado.

![A caixa Renomeado múltiple: as máscaras, buscar e substituír, as opcións, o contador e a lista de nomes vellos e novos](shots/multi-rename.svg)

Un novo nome fórmase en tres pasos.

**As máscaras.** *Máscara de nome* constrúe o nome e *Máscara de extensión* a extensión. O texto tómase tal cal, e
un marcador entre corchetes substitúese:

| Marcador | Representa |
|---|---|
| `[N]` | O nome vello sen a súa extensión |
| `[N3]` | O seu terceiro carácter |
| `[N2-5]` | Do segundo ao quinto carácter |
| `[N2-]` | Desde o segundo carácter en diante |
| `[N2,4]` | Catro caracteres desde o segundo |
| `[N-3-]` | Os últimos tres caracteres |
| `[E]` | A extensión vella, cortada das mesmas maneiras |
| `[P]` | O nome do directorio onde está o ficheiro, cortado das mesmas maneiras |
| `[C]` | Un contador, a partir de *Contador*, *Paso* e *Díxitos* |
| `[C10+5:3]` | Un contador que comeza en 10, avanza de 5 en 5 e ten tres díxitos: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | A data e a hora de modificación do ficheiro |
| `[[]` `[]]` | Un `[` e un `]` |

Unha máscara de extensión baleira deixa o nome sen punto.

**Buscar e substituír.** *Buscar* e *Substituír por* actúan sobre o nome enteiro que fixeron as máscaras.

- *Expresión regular* toma a busca como unha expresión regular; a substitución pode entón usar `\1` para un grupo.
- *Distinguir maiúsculas* distingue as maiúsculas das minúsculas.
- *Só a 1ª coincidencia* substitúe unha coincidencia en cada nome, non todas.

**Maiúsculas.** *Sen cambios*, *minúsculas*, *MAIÚSCULAS*, *Cada Palabra* ou *Só a primeira*.

*Limpar nomes* arranxa os nomes antes dos tres pasos: os bytes que non son UTF-8 lense na *Páxina de códigos* que
escolla, os caracteres de control pasan a `_`, e os nomes dun mesmo directorio que só difiren en maiúsculas
numéranse.

Un ficheiro cuxo nome sae igual déixase como está. Os nomes que se intercambian entre ficheiros, `a` a `b` e `b` a
`a`, renoméanse correctamente.

### Nomes que precisan limpeza

*Ficheiro > Ferramentas de renomeado > Seleccionar nomes defectuosos* marca cada ficheiro do panel cuxo nome
cambiaría *Limpar nomes*: un nome que non é UTF-8 válido, un escrito en forma Unicode descomposta, un con algún
carácter de control, e os nomes que só difiren doutro en maiúsculas. `Alt+A` con *Limpar nomes* marcada renomeaos
entón.

## Eliminar

`F8`, ou `Del` coa liña de ordes baleira, elimina o marcado despois de preguntar. `Shift+F8`, `Shift+Del` ou
*Ficheiro > Eliminar un só ficheiro* elimina o ficheiro baixo o cursor sexa o que sexa o que estea marcado.

![A caixa Eliminar preguntando se se elimina un ficheiro, coa opción Borrado recursivo](shots/erase.svg)

- *Borrado recursivo* elimina os directorios con todo o que conteñen sen preguntar por cada un.
- *Mover á Papeleira* aparece cando se usa a [Papeleira](drives.md#a-papeleira). Sen marcar, os ficheiros
  elimínanse definitivamente.

Sen *Borrado recursivo* pregúntase por un directorio que non está baleiro, e polos ficheiros nos que non pode
escribir; cada pregunta pode responderse para todos os restantes. Que preguntas se fan é algo que se
fixa na páxina de [Confirmacións](settings.md#confirmacións) da configuración.

Unha eliminación longa pode mandarse ao segundo plano, como unha copia.

## Desfacer

`Ctrl+Z`, ou *Ficheiro > Desfacer operación*, desfai a última operación con ficheiros, e se se preme de novo, a
anterior, ata cincuenta. Di o que vai facer e pregunta primeiro.

| Operación | Que fai Desfacer |
|---|---|
| Unha copia, `F5` ou pegar | Elimina o que fixo a copia, pero só os ficheiros que ninguén cambiou desde entón: á Papeleira no disco, definitivamente noutros sitios |
| Un movemento, `F6` ou cortar e pegar | Devolve os ficheiros ao seu sitio |
| Un renomeado, `F6`, `Alt+F6`, `Shift+F6` ou `Alt+A` | Devolve os nomes vellos |
| Eliminar á [Papeleira](drives.md#a-papeleira) | Restaura os ficheiros da Papeleira |
| O novo directorio de `F7` | Elimínao, se aínda está baleiro |

Un ficheiro que substituíu unha copia ou un movemento perdeuse para sempre, e a pregunta di cantos eran. Non se
poden desfacer a eliminación definitiva, os atributos e as ligazóns, nin tampouco unha copia ou un movemento cara a
un arquivo ou desde el. A lista de operacións dura ata que Navigator saia e compártena todas as xanelas do xestor
de ficheiros. Mentres a liña de ordes ten texto, `Ctrl+Z` queda para a liña de ordes.

## Atributos do ficheiro

`Alt+E` cambia os atributos do marcado. Só se aplica o que cambie, así que os ficheiros que difiren noutros aspectos
conservan as súas diferenzas. *Recursivo* aplica o cambio tamén a todo o que hai dentro dos directorios.

![A caixa Atributos do ficheiro na súa páxina Modo: os bits de permisos, o modo octal, o usuario, o grupo e a data](shots/file-attributes.svg)

- *Modo* ten os permisos: unha grella de lectura, escritura e execución para o propietario, o grupo e os demais, o
  mesmo que un número octal, o propietario e o grupo, e a data e a hora. Na grella, `R`, `W` e `X` marcan unha fila
  enteira.
- *ACL* lista as entradas de control de acceso ademais do modo, e engade, edita e elimínaas.
- *Xattrs* lista os atributos estendidos.
- *Marcas* ten as marcas do sistema de ficheiros, como inmutable e só engadir.

Unha caixa que mostra `?` significa que os ficheiros difiren nese punto; déixea como está para que cada ficheiro
conserve o seu.

### Entradas ACL

*Engadir* e *Editar* na páxina *ACL* abren unha entrada. *Tipo* di se nomea un usuario ou un grupo, *Nome* escolle
cal, e os *Permisos* son *Ler*, *Escribir* e *Exec*. *Predeterminada, herdada polos novos* converte a entrada nunha
entrada predeterminada dun directorio: o que se cree dentro do directorio herdaa.

### Atributos estendidos

*Engadir* e *Editar* na páxina *Xattrs* abren un atributo, o seu *Nome* e o seu *Valor*. Un valor é texto, ou `0x`
seguido de díxitos hexadecimais, ou `0s` seguido de base64. As comiñas arredor dun valor fan que siga sendo texto.

## Ligazóns

`Shift+F5` crea ligazóns ao marcado no directorio que indique.

![A caixa Crear ligazón: onde vai a ligazón, simbólica ou forte, e a opción Ligazón relativa](shots/links.svg)

- *Ligazón simbólica* crea un ficheiro pequeno que garda a ruta do orixinal. Pode apuntar a un directorio, e a
  outro disco.
- *Ligazón forte* dálle a un ficheiro un segundo nome. Só funciona con ficheiros, e só dentro do mesmo sistema de
  ficheiros.
- *Ligazón relativa* escribe a ruta relativa á ligazón, de modo que a ligazón e o orixinal poden moverse xuntos. Só
  se aplica ás ligazóns simbólicas.

*Ficheiro > Ligazóns* ofrece máis: editar a onde apunta unha ligazón, facer as ligazóns relativas ou absolutas,
marcar as ligazóns rotas e mostrar todos os nomes que ten un ficheiro con ligazóns fortes.

### Cambiar a onde apuntan as ligazóns

*Ficheiro > Ligazóns > Editar o destino da ligazón* cambia as ligazóns simbólicas seleccionadas.

- Con unha ligazón seleccionada, unha liña contén o seu destino para que o edite. *Ligazón relativa* escribe o novo
  destino relativo á ligazón.
- Con varias, *Buscar* e *Substituír por* cambian a mesma parte de cada destino, que é o que precisa unha árbore
  que se moveu.

*Facer relativa* e *Facer absoluta* reescriben o destino de cada ligazón seleccionada do outro modo, chegando ao
mesmo ficheiro. *Seleccionar ligazóns rotas* marca cada ligazón do panel que non apunta a ningures: as marcadas con
`!` na lista cando non mostra iconas.

### Todos os nomes dun ficheiro

Un ficheiro con ligazóns fortes ten varios nomes, quizais en directorios distintos. *Ficheiro > Ligazóns > Mostrar
ligazóns fortes* atopa todos os nomes que ten no seu sistema de ficheiros o ficheiro baixo o cursor e lístaos no
panel, como [Buscar ficheiro](panels.md#buscar-ficheiro) lista o que atopou; `Enter` en `..` volve atrás. Os directorios
que non pode ler sáltanse, así que pode que se atopen menos nomes dos que ten o ficheiro. A columna *Ligazóns* da
vista detallada mostra cantos nomes ten un ficheiro.

## Dividir e combinar

*Ficheiro > Dividir/combinar* actúa sobre o ficheiro baixo o cursor, e é o nome do ficheiro o que decide cal das
dúas cousas fai.

### Dividir

Calquera ficheiro ordinario divídese en partes chamadas `NAME.001`, `NAME.002` e así sucesivamente, no directorio
que indique.

![A caixa Dividir ficheiro: onde van as partes, o tamaño dunha parte e a opción do ficheiro de verificación](shots/split.svg)

- *Tamaño parte* é o tamaño de cada parte: un número de bytes, ou un número seguido de `K`, `M` ou `G`, como `100M`
  ou `1.44M`.
- *Escribir ficheiro de verificación (.crc)* escribe ademais `NAME.crc`, que contén o nome, o tamaño e a suma de
  verificación do ficheiro. Con el pódese comprobar o ficheiro combinado.

Un ficheiro que non supera o tamaño dunha parte non se divide. Total Commander, Double Commander e 7-Zip poden
combinar estas partes.

### Combinar

Sobre unha parte (`NAME.001`) ou sobre o `NAME.crc` dun conxunto, a orde volve xuntar o ficheiro no directorio que
indique. Le as partes en orde ata que falta unha. Con un ficheiro `.crc` comproba tamén o resultado; se a suma de
verificación non coincide, o ficheiro consérvase e avísase.

## Codificar e descodificar en UU

A codificación UU converte calquera ficheiro en texto simple que se pode enviar a onde só se permite texto.

### Codificar

`Ctrl+F7` codifica o ficheiro baixo o cursor en `NAME.uue`. Un ficheiro grande escríbese en seccións, un ficheiro
cada unha.

![A caixa Codificar UU: o ficheiro que se escribe, os prefixos, o nivel de verificación, as liñas por sección e os fins de liña](shots/uu-encode.svg)

- *Prefixos* engaden liñas antes dos datos: a data e a hora do ficheiro, a táboa de caracteres usada e
  estatísticas.
- *Nivel de verificación* engade sumas de verificación para poder atopar danos ao descodificar: ningunha, do
  ficheiro enteiro, de cada sección, de cada liña ou a de 64 bits.
- *Liñas por sección* é cantas liñas de datos van a unha sección.
- *Formato do ficheiro* escolle como rematan as liñas: como en DOS ou como en UNIX.

### Descodificar

`Ctrl+F8` descodifica o ficheiro baixo o cursor no directorio que indique. Un ficheiro pode conter varios
ficheiros codificados e as súas seccións en calquera orde.

- *Comprobar os existentes* pregunta antes de substituír un ficheiro que xa está alí.
- *Mostrar mensaxes de erro* mostra cada erro que se atopa nos datos.
- *Gardar ficheiros rotos* escribe un ficheiro mesmo cando os seus datos estaban danados.

## Sumas de verificación

Unha lista de sumas de verificación contén un resumo de cada ficheiro, para poder comprobar máis tarde se os
ficheiros se danaron ou cambiaron.

![A caixa Calcular sumas de verificación: cinco algoritmos, unha lista ou unha lista por ficheiro, e o nome da lista](shots/checksums.svg)

*Ficheiro > Codificación > Sumas de verificación > Calcular* calcula o resumo dos ficheiros marcados, e de todo o
que hai dentro dun directorio marcado.

- *Algoritmo* é *MD5*, *SHA-1*, *SHA-256*, *SHA-512* ou *BLAKE2b*.
- *Unha lista para todos* escribe unha única lista, co nome indicado na liña *Ficheiro lista*. *Cada ficheiro a súa
  lista* escribe unha lista xunto a cada ficheiro.

*Verificar* le as listas marcadas, ou a que está baixo o cursor, calcula de novo o resumo dos ficheiros que
nomean e informa de cantos coincidiron. Os ficheiros que non coincidiron, ou que faltan, aparecen en *Problemas*.

As listas son as que escriben e comproban `md5sum`, `sha256sum` e os seus parentes, así que cada lado pode verificar
o do outro. O algoritmo dunha lista dedúcese do seu nome, como `.sha256sum`, `.sha256` ou `SHA256SUMS`, e se non, da
lonxitude dos seus resumos.

## Cifrado

*Ficheiro > Codificación > Cifrado* cifra e descifra ficheiros con GnuPG (`gpg`) ou `age`. Un programa que non
está instalado aparece en gris.

![A caixa Cifrar ficheiros: o programa, unha frase de paso ou as claves dos destinatarios, e dúas opcións](shots/encryption.svg)

*Cifrar* actúa sobre os ficheiros marcados, e sobre todo o que hai dentro dun directorio marcado. Cada ficheiro
escríbese xunto a si mesmo como `NAME.gpg` ou `NAME.age`.

- *Programa* é *GnuPG (gpg)* ou *age*.
- *Cifrar para* unha *Frase de paso*, escrita dúas veces, ou para as *Claves dos destinatarios*. Os destinatarios
  sepáranse con espazos: ID de clave ou pegadas dixitais para gpg, claves ou ficheiros de claves para age.
  *Claves* escolle entre as claves de gpg.
- *Armadura ASCII* escribe os ficheiros cifrados como texto; gpg chámaos `NAME.asc`.
- *Eliminar orixinais* elimina cada ficheiro unha vez escrita a súa copia cifrada.

*Descifrar* actúa sobre os ficheiros cifrados marcados, ou o que está baixo o cursor, e escribe cada un de novo
xunto a si mesmo co seu nome sen a terminación. Só se pide unha frase de paso cando un ficheiro a necesita, e unha
soa vez para todos.

## Converter texto

*Ficheiro > Codificación > Converter texto* reescribe os ficheiros de texto marcados, ou o que está baixo o cursor,
noutra codificación ou con outros fins de liña. Cada ficheiro cámbiase no seu sitio.

![A caixa Converter ficheiros de texto: a codificación na que escribir, como ler os outros ficheiros e os fins de liña](shots/convert-text.svg)

- *Codificación* é a codificación na que se escriben os ficheiros.
- *Ler o non UTF-8 como* é a codificación que se supón para un ficheiro que non é UTF-8 e non ten marca de orde de
  bytes. Se non se escolle ningunha, ese ficheiro déixase como está.
- *Fins de liña*: *Manter os de cada liña*, *LF (Unix)*, *CRLF (DOS, Windows)* ou *CR (Mac clásico)*.
- *Manter as horas* dálle a cada ficheiro reescrito a hora que tiña.

Un ficheiro que parece binario, un cuxo texto non pode escribir a codificación escollida e un ficheiro moi grande
déixanse como están, e dise por que. Un ficheiro que quedaría sen cambios non se escribe.

## Abrir con

*Ficheiro > Abrir con* abre o ficheiro baixo o cursor nunha das aplicacións do escritorio, escollida dunha lista das
que manexan o seu tipo, a habitual primeiro.

- *Outras aplicacións* lista todas as demais aplicacións instaladas.
- *Facer predeterminado* escolle a aplicación na que se abrirá o tipo a partir de agora, e non abre nada.
- *Orde* pide unha liña de ordes propia. `!.!` nela representa o ficheiro; sen iso, o nome do ficheiro vai ao
  final. A orde execútase na consola, e cada extensión garda un historial das ordes usadas.

Necesita o `gio` do escritorio ou as ferramentas de KDE; vexa *Integración co escritorio* na páxina de
[Comunicacións](settings.md#comunicacións) da configuración. Un ficheiro dun servidor descárgase primeiro. O que
cambia unha aplicación non se devolve; o que cambia unha *Orde* si se devolve, cando a orde remata.

`Enter` nun ficheiro que ningunha entrada de `extensions.ini` recolle tamén o abre na aplicación do escritorio,
mentres estea marcada *Outros ficheiros ao escritorio* na páxina de [Paneis de ficheiros](settings.md#paneis-de-ficheiros)
da configuración.

## Imprimir

`Ctrl+F9`, ou *Ficheiro > Imprimir*, imprime os ficheiros marcados despois de preguntar. Van á impresora do sistema
mediante `lp`, ou `lpr` onde non hai `lp`, que imprimen en `$PRINTER` ou na impresora predeterminada. Os directorios
sáltanse, e cada ficheiro desmárcase unha vez que foi á impresora. O editor imprime o seu texto con `F8`.
