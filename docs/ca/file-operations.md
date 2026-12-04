# Operacions amb fitxers

Copiar, moure, enllaçar, dividir i codificar actuen sobre la selecció: els fitxers marcats del plafó actiu, o el
fitxer que hi ha sota el cursor quan no n'hi ha cap de marcat. La majoria s'obren amb el directori de l'altre plafó
com a lloc on deixar el resultat.

## Copiar i moure

`F5` copia la selecció i `F6` la reanomena o la mou. Tots dos obren el mateix quadre: una línia que diu on anar, els
modes de còpia i quatre opcions.

![El quadre Copia: on copiar, què fer amb els fitxers que ja hi són i quatre opcions](shots/copy.svg)

### On

El que escriviu a la línia decideix què passa:

| Escriviu | Què vol dir |
|---|---|
| Un directori que existeix, o un nom acabat en `/` | Els fitxers van a aquest directori |
| Un nom amb `*` o `?` | Cada fitxer es reanomena segons aquesta màscara, al lloc on va |
| Qualsevol altre nom, amb un sol fitxer seleccionat | El nou nom del fitxer |
| Qualsevol altre nom, amb diversos fitxers seleccionats | Un directori que es crea i on es copia |

Una màscara s'aplica al nom i a l'extensió per separat: `*.bak` dona a cada fitxer l'extensió `bak`. Una màscara
sense punt cobreix tot el nom, de manera que `*` deixa cada nom tal com és.

`F10`, o el botó *Arbre*, tria el directori en un arbre. `Down` a la línia obre l'historial dels llocs on heu copiat
abans.

### Què fer amb els fitxers que ja hi són

| Mode | Què fa |
|---|---|
| *Sobreescriu tots els existents* | Els substitueix sense preguntar |
| *Afegeix a tots els existents* | Afegeix cada fitxer al final del que ja hi és |
| *Pregunta abans de sobreescriure* | Ho pregunta per a cadascun. La resposta es pot fer valer per a tots els altres |
| *Omet tots els existents* | Els deixa estar i copia els altres |
| *Actualitza els vells* | Substitueix un fitxer només quan el que es copia és més nou |

Quan pregunta, *Reanomena* us permet donar un altre nom a la còpia.

### Opcions

- *Comprova l'espai lliure* s'atura abans de copiar quan la destinació té massa poc espai.
- *Conserva els atributs* manté els permisos, el propietari i les dates de les còpies. El que no s'ha pogut
  conservar s'informa; la còpia en si es fa igualment.
- *Segueix enllaços* copia allò a què apunta un enllaç, no l'enllaç mateix.
- *Suprimeix l'origen* esborra els originals un cop copiats, cosa que fa de la còpia un moviment.

El mode i les opcions es recorden fins que sortiu de Navigator.

### Mentre s'executa

El quadre de progrés mostra la velocitat i el temps restant. *Fons* envia la còpia a segon pla perquè pugueu seguir
treballant: a la barra de menús apareix un percentatge, i un clic damunt el torna a portar al quadre. Si la còpia té
una pregunta mentre és a segon pla, el percentatge mostra un `?` i us espera. *Atura* pregunta abans d'abandonar la
còpia.

Els fitxers copiats perden la marca; els fitxers omesos la conserven.

`Ctrl+Z` desfà la còpia; vegeu [Desfer](#desfer).

## Crear un directori

`F7` crea un directori al plafó actiu. Escriviu un camí com `a/b/c` per crear tots els directoris intermedis, o
diversos noms separats per `;` per crear-ne diversos.

![El quadre Crea un directori, amb una línia per al nom](shots/make-directory.svg)

## Reanomenament ràpid

`Shift+F6`, o *Fitxer > Eines de reanomenament > Reanomenament ràpid*, demana en un quadre petit el nou nom del
fitxer que hi ha sota el cursor. Reanomena un sol fitxer allà on és; per moure un fitxer, o per reanomenar-ne
diversos amb una màscara, useu `F6`.

## Reanomenament múltiple

`Alt+A`, o *Fitxer > Eines de reanomenament > Reanomenament múltiple*, reanomena els fitxers marcats amb un sol
patró. La llista de la meitat inferior mostra tots els noms nous abans de fer res, i la línia de sota diu què falla
quan un nom no es pot usar: un nom buit, un nom amb `/`, dos fitxers amb el mateix nom o un nom que ja és ocupat.

![El quadre Reanomenament múltiple: les màscares, cerca i substitució, opcions, el comptador i la llista de noms vells i nous](shots/multi-rename.svg)

Un nom nou es fa en tres passos.

**Les màscares.** *Màscara de nom* construeix el nom i *Màscara d'extensió* l'extensió. El text es pren tal com és, i
un marcador entre claudàtors se substitueix:

| Marcador | Representa |
|---|---|
| `[N]` | El nom vell sense l'extensió |
| `[N3]` | El seu tercer caràcter |
| `[N2-5]` | Els seus caràcters del segon al cinquè |
| `[N2-]` | Del segon caràcter en endavant |
| `[N2,4]` | Quatre caràcters a partir del segon |
| `[N-3-]` | Els tres últims caràcters |
| `[E]` | L'extensió vella, retallada de les mateixes maneres |
| `[P]` | El nom del directori on és el fitxer, retallat de les mateixes maneres |
| `[C]` | Un comptador, segons *Comptador*, *Pas* i *Dígits* |
| `[C10+5:3]` | Un comptador que comença a 10, avança de 5 en 5 i té tres dígits: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | La data i l'hora de modificació del fitxer |
| `[[]` `[]]` | Un `[` i un `]` |

Una màscara d'extensió buida deixa el nom sense punt.

**Cerca i substitució.** *Cerca* i *Canvia per* actuen sobre el nom sencer que han fet les màscares.

- *Expressió regular* pren la cerca com una expressió regular; la substitució pot usar llavors `\1` per a un grup.
- *Distingeix majúscules* distingeix les majúscules de les minúscules.
- *Només la 1a coincidència* substitueix una sola coincidència a cada nom, no totes.

**Majúscules i minúscules.** *Sense canvis*, *minúscules*, *MAJÚSCULES*, *Cada Paraula* o *Només la primera*.

*Neteja els noms* repara els noms abans dels tres passos: els bytes que no són UTF-8 es llegeixen en la *Pàgina de
codis* que trieu, els caràcters de control es converteixen en `_`, i els noms d'un mateix directori que només
difereixen per les majúscules es numeren.

Un fitxer el nom del qual queda igual es deixa estar. Els noms que s'intercanvien entre fitxers, `a` a `b` i `b` a
`a`, es reanomenen correctament.

### Noms que cal netejar

*Fitxer > Eines de reanomenament > Selecciona noms defectuosos* marca tots els fitxers del plafó el nom dels quals
canviaria *Neteja els noms*: un nom que no és UTF-8 vàlid, un escrit en una forma Unicode descomposta, un amb un
caràcter de control, i els noms que difereixen d'un altre només per les majúscules. Després `Alt+A` amb *Neteja els
noms* marcat els reanomena.

## Suprimir

`F8`, o `Del` amb la línia d'ordres buida, suprimeix la selecció després de preguntar. `Shift+F8`, `Shift+Del` o
*Fitxer > Suprimeix un sol fitxer* suprimeix el fitxer que hi ha sota el cursor, sigui el que sigui el que estigui
marcat.

![El quadre Suprimeix preguntant si s'ha de suprimir un fitxer, amb l'opció Supressió recursiva](shots/erase.svg)

- *Supressió recursiva* suprimeix els directoris amb tot el que contenen sense preguntar per cada un.
- *Mou a la Paperera* es mostra quan la [Paperera](drives.md#la-paperera) és en ús. Si no és marcada, els fitxers se
  suprimeixen definitivament.

Sense *Supressió recursiva* se us pregunta per un directori que no és buit i per fitxers en què no podeu escriure;
cada pregunta es pot respondre per a tots els altres. Quines preguntes es fan és a la pàgina
[Confirmacions](settings.md#confirmacions) de la configuració.

Una supressió llarga es pot enviar a segon pla, com una còpia.

## Desfer

`Ctrl+Z`, o *Fitxer > Desfés l'operació*, desfà l'última operació amb fitxers, i si el torneu a prémer la
d'abans, fins a cinquanta. Diu què està a punt de fer i pregunta primer.

| Operació | Què fa Desfés |
|---|---|
| Una còpia, `F5` o un enganxat | Elimina el que ha fet la còpia, però només els fitxers que res no ha canviat des d'aleshores: a la Paperera al disc, definitivament en altres llocs |
| Un moviment, `F6` o un retallat i enganxat | Torna a moure els fitxers |
| Un reanomenament, `F6`, `Alt+F6`, `Shift+F6` o `Alt+A` | Retorna els noms vells |
| Suprimir a la [Paperera](drives.md#la-paperera) | Restaura els fitxers de la Paperera |
| El directori nou de `F7` | L'elimina, si encara és buit |

Un fitxer que una còpia o un moviment ha substituït s'ha perdut definitivament, i la pregunta diu quants n'hi havia.
Suprimir definitivament, els atributs i els enllaços no es poden desfer, ni tampoc una còpia o un moviment cap a un
arxiu o des d'un arxiu. La llista d'operacions dura fins que Navigator se surt i és compartida per totes les
finestres del gestor de fitxers. Mentre la línia d'ordres té text, `Ctrl+Z` es deixa per a la línia d'ordres.

## Atributs del fitxer

`Alt+E` canvia els atributs de la selecció. Només s'aplica el que canvieu, de manera que els fitxers que difereixen
en altres aspectes conserven les seves diferències. *Recursiu* aplica el canvi també a tot el que hi ha dins dels
directoris.

![El quadre Atributs del fitxer a la pàgina Mode: els bits de permís, el mode en octal, l'usuari, el grup i la data](shots/file-attributes.svg)

- *Mode* té els permisos: una graella de lectura, escriptura i execució per al propietari, el grup i els altres, el
  mateix que un número octal, el propietari i el grup, i la data i l'hora. A la graella, `R`, `W` i `X` marquen una
  fila sencera.
- *ACL* llista les entrades de control d'accés a més del mode, i en afegeix, en edita i en elimina.
- *Xattrs* llista els atributs estesos.
- *Indicadors* té els indicadors del sistema de fitxers, com ara immutable i només per afegir.

Una casella que mostra `?` vol dir que els fitxers difereixen en això; deixeu-la estar per mantenir cada fitxer tal
com és.

### Entrades ACL

*Afegeix* i *Edita* a la pàgina *ACL* obren una entrada. *Tipus* diu si anomena un usuari o un grup, *Nom* tria quin,
i *Permisos* són *Llegeix*, *Escriu* i *Exec*. *Predeterminada, l'hereten els nous* en fa una entrada predeterminada
d'un directori: el que es crea dins del directori l'hereta.

### Atributs estesos

*Afegeix* i *Edita* a la pàgina *Xattrs* obren un atribut, amb el seu *Nom* i el seu *Valor*. Un valor és text, o
`0x` seguit de dígits hexadecimals, o `0s` seguit de base64. Les cometes al voltant d'un valor el mantenen com a text.

## Enllaços

`Shift+F5` crea enllaços a la selecció al directori que anomeneu.

![El quadre Crea un enllaç: on va l'enllaç, simbòlic o fort, i l'opció Enllaç relatiu](shots/links.svg)

- *Enllaç simbòlic* crea un fitxer petit que conté el camí de l'original. Pot apuntar a un directori, i a un altre
  disc.
- *Enllaç fort* dona un segon nom a un fitxer. Només funciona amb fitxers, i només dins del mateix sistema de fitxers.
- *Enllaç relatiu* escriu el camí relatiu a l'enllaç, de manera que l'enllaç i l'original es poden moure junts.
  S'aplica només als enllaços simbòlics.

*Fitxer > Enllaços* en té més: editar on apunta un enllaç, fer els enllaços relatius o absoluts, marcar els enllaços
trencats i mostrar tots els noms que té un fitxer amb enllaços forts.

### Canviar on apunten els enllaços

*Fitxer > Enllaços > Edita la destinació de l'enllaç* canvia els enllaços simbòlics seleccionats.

- Amb un sol enllaç seleccionat, una línia en conté la destinació perquè la editeu. *Enllaç relatiu* escriu la nova
  destinació relativa a l'enllaç.
- Amb diversos, *Cerca* i *Canvia per* canvien la mateixa part de totes les destinacions, que és el que cal quan un
  arbre s'ha mogut.

*Fes relatiu* i *Fes absolut* reescriuen la destinació de cada enllaç seleccionat de l'altra manera, arribant al
mateix fitxer. *Selecciona els enllaços trencats* marca tots els enllaços del plafó que no apunten enlloc: els
marcats amb `!` al llistat quan no mostra icones.

### Tots els noms d'un fitxer

Un fitxer amb enllaços forts té diversos noms, potser en directoris diferents. *Fitxer > Enllaços > Mostra els
enllaços forts* troba tots els noms que té el fitxer que hi ha sota el cursor al seu sistema de fitxers i els llista
al plafó, com [Cerca fitxers](panels.md#cerca-de-fitxers) llista el que ha trobat; `Enter` sobre `..` torna enrere. Els
directoris que no podeu llegir s'ometen, de manera que es poden trobar menys noms dels que té el fitxer. La columna
*Enllaços* de la vista detallada mostra quants noms té un fitxer.

## Dividir i combinar

*Fitxer > Divideix/combina* actua sobre el fitxer que hi ha sota el cursor, i el nom del fitxer decideix quina de les
dues coses fa.

### Dividir

Qualsevol fitxer ordinari es divideix en parts anomenades `NAME.001`, `NAME.002` i així successivament, al directori
que anomeneu.

![El quadre Divideix el fitxer: on van les parts, la mida d'una part i l'opció del fitxer de verificació](shots/split.svg)

- *Mida part* és la mida de cada part: un nombre de bytes, o un nombre seguit de `K`, `M` o `G`, com `100M` o
  `1.44M`.
- *Escriu el fitxer de verificació (.crc)* escriu també `NAME.crc`, que conté el nom, la mida i la suma de
  verificació del fitxer. Amb ell, es pot comprovar el fitxer combinat.

Un fitxer que no és més gran que una part no es divideix. Total Commander, Double Commander i 7-Zip poden combinar
aquestes parts.

### Combinar

Sobre una part (`NAME.001`) o sobre el `NAME.crc` d'un conjunt, l'ordre torna a ajuntar el fitxer al directori que
anomeneu. Llegeix les parts en ordre fins que en falta una. Amb un fitxer `.crc` també en comprova el resultat; si la
suma de verificació no coincideix, el fitxer es conserva i se us avisa.

## Codificar i descodificar amb UU

La codificació UU converteix qualsevol fitxer en text pla que es pot enviar allà on només es permet text.

### Codificar

`Ctrl+F7` codifica el fitxer que hi ha sota el cursor a `NAME.uue`. Un fitxer gran s'escriu en seccions, un fitxer per
a cadascuna.

![El quadre Codifica en UU: el fitxer que s'escriu, els prefixos, el nivell de verificació, les línies per secció i els finals de línia](shots/uu-encode.svg)

- *Prefixos* afegeixen línies abans de les dades: la data i l'hora del fitxer, la taula de caràcters usada i
  estadístiques.
- *Nivell de verificació* afegeix sumes de verificació perquè es pugui trobar el dany en descodificar: cap, del fitxer
  sencer, de cada secció, de cada línia, o la de 64 bits.
- *Línies per secció* és quantes línies de dades van a una secció.
- *Format del fitxer* tria com acaben les línies: com a DOS o com a UNIX.

### Descodificar

`Ctrl+F8` descodifica el fitxer que hi ha sota el cursor al directori que anomeneu. Un fitxer pot contenir diversos
fitxers codificats i les seves seccions en qualsevol ordre.

- *Comprova els existents* pregunta abans de substituir un fitxer que ja hi és.
- *Mostra els missatges d'error* mostra cada error trobat a les dades.
- *Desa els fitxers trencats* escriu un fitxer fins i tot quan les seves dades estaven malmeses.

## Sumes de verificació

Una llista de sumes de verificació conté un resum de cada fitxer, de manera que els fitxers es puguin comprovar més
tard per detectar-hi danys o canvis.

![El quadre Calcula sumes de verificació: cinc algorismes, una llista o una llista per fitxer, i el nom de la llista](shots/checksums.svg)

*Fitxer > Codificació > Sumes de verificació > Calcula* calcula el resum dels fitxers marcats, i de tot el que hi ha
dins d'un directori marcat.

- *Algorisme* és *MD5*, *SHA-1*, *SHA-256*, *SHA-512* o *BLAKE2b*.
- *Una llista per a tots* escriu una sola llista, amb el nom de la línia *Fitxer llista*. *Cada fitxer la seva llista*
  escriu una llista al costat de cada fitxer.

*Verifica* llegeix les llistes marcades, o la llista que hi ha sota el cursor, calcula de nou el resum dels fitxers
que anomenen i informa de quants han coincidit. Els fitxers que no han coincidit, o que falten, es llisten sota
*Problemes*.

Les llistes són les que escriuen i comproven `md5sum`, `sha256sum` i els seus parents, de manera que cada banda pot
verificar les de l'altra. L'algorisme d'una llista es coneix pel seu nom, com `.sha256sum`, `.sha256` o `SHA256SUMS`,
i si no per la longitud dels seus resums.

## Xifratge

*Fitxer > Codificació > Xifratge* xifra i desxifra fitxers amb GnuPG (`gpg`) o `age`. Un programa que no és instal·lat
apareix en gris.

![El quadre Xifra fitxers: el programa, una frase de pas o les claus dels destinataris, i dues opcions](shots/encryption.svg)

*Xifra* actua sobre els fitxers marcats, i sobre tot el que hi ha dins d'un directori marcat. Cada fitxer s'escriu al
costat de si mateix com a `NAME.gpg` o `NAME.age`.

- *Programa* és *GnuPG (gpg)* o *age*.
- *Xifra per a* una *Frase de pas*, escrita dues vegades, o per a *Claus dels destinataris*. Els destinataris se
  separen amb espais: identificadors o empremtes de clau per a gpg, claus o fitxers de claus per a age. *Claus*
  tria entre les claus de gpg.
- *Cuirassa ASCII* escriu els fitxers xifrats com a text; gpg els anomena `NAME.asc`.
- *Suprimeix els originals* elimina cada fitxer un cop escrita la seva còpia xifrada.

*Desxifra* actua sobre els fitxers xifrats marcats, o sobre el que hi ha sota el cursor, i escriu cadascun de nou al
seu costat amb el seu nom sense la terminació. Només es demana una frase de pas quan un fitxer en necessita una, i
una sola vegada per a tots.

## Converteix el text

*Fitxer > Codificació > Converteix el text* reescriu els fitxers de text marcats, o el que hi ha sota el cursor, en
una altra codificació o amb uns altres finals de línia. Cada fitxer es canvia al seu lloc.

![El quadre Converteix fitxers de text: la codificació en què s'escriu, com llegir els altres fitxers i els finals de línia](shots/convert-text.svg)

- *Codificació* és la codificació en què s'escriuen els fitxers.
- *Llegeix el no UTF-8 com* és la codificació que se suposa per a un fitxer que no és UTF-8 i no té marca d'ordre de
  bytes. Si no se'n tria cap, aquest fitxer es deixa estar.
- *Finals de línia*: *Els de cada línia*, *LF (Unix)*, *CRLF (DOS, Windows)* o *CR (Mac clàssic)*.
- *Conserva les hores* dona a cada fitxer reescrit l'hora que tenia.

Un fitxer que sembla binari, un el text del qual la codificació triada no pot escriure, i un fitxer molt gran es
deixen estar, i se us diu per què. Un fitxer que quedaria sense canvis no s'escriu.

## Obre amb

*Fitxer > Obre amb* obre el fitxer que hi ha sota el cursor en una de les aplicacions de l'escriptori, triada d'una
llista de les que gestionen el seu tipus, amb l'habitual primer.

- *Altres aplicacions* llista totes les altres aplicacions instal·lades.
- *Fes-lo predeterminat* tria l'aplicació en què s'obrirà el tipus d'ara endavant, i no obre res.
- *Ordre* demana una línia d'ordres vostra. `!.!` hi representa el fitxer; sense ell, el nom del fitxer va al
  final. L'ordre s'executa a la consola, i cada extensió guarda un historial de les ordres usades.

Necessita el `gio` de l'escriptori o les eines de KDE; vegeu *Integració amb l'escriptori* a la pàgina
[Comunicacions](settings.md#comunicacions) de la configuració. Un fitxer d'un servidor es baixa primer. El que
canvia una aplicació no s'hi torna a enviar; el que canvia una *Ordre* sí, un cop l'ordre acaba.

`Enter` sobre un fitxer que cap entrada d'`extensions.ini` no accepta l'obre també a l'aplicació de l'escriptori,
mentre *Altres fitxers a l'escriptori* és marcat a la pàgina [Plafons de fitxers](settings.md#plafons-de-fitxers) de la
configuració.

## Imprimeix

`Ctrl+F9`, o *Fitxer > Imprimeix*, imprimeix els fitxers seleccionats després de preguntar. Van a la impressora del
sistema mitjançant `lp`, o `lpr` allà on no hi ha `lp`, que imprimeixen a `$PRINTER` o a la impressora predeterminada.
Els directoris s'ometen, i cada fitxer perd la marca un cop ha anat a la impressora. L'editor imprimeix el seu text
amb `F8`.
