# La línia d'ordres i la consola

Sota els plafons hi ha una línia d'ordres, i darrere les finestres hi ha una consola: un terminal en què s'executa el vostre intèrpret d'ordres.

## La línia d'ordres

Tot el que escriviu mentre un plafó té el teclat va a la línia d'ordres. `Enter` l'executa a l'intèrpret d'ordres, al
directori del plafó actiu, i la sortida apareix a la consola.

![La línia d'ordres amb «cat s» escrit i la llista dels dos noms que el completen](shots/completion.svg)

| Tecla | Què fa |
|---|---|
| `Enter` | Executa l'ordre |
| `Ctrl+Enter` | Posa a la línia el nom del fitxer que hi ha sota el cursor |
| `Ctrl+E`, `Ctrl+X` | Recupera l'ordre anterior i la següent |
| `Tab` | Completa la paraula que s'està escrivint, quan la línia té text |
| `Esc` | Esborra la línia |

Mentre la línia té text, `Left`, `Right`, `Home` i `End` l'editen. `Enter` sobre un programa d'un plafó l'executa.

Després d'una ordre, els plafons tornen a llegir els seus directoris, i el plafó actiu segueix l'intèrpret d'ordres si l'ordre
ha canviat de directori.

## La consola

`Ctrl+O` amaga les finestres i mostra la consola; un altre `Ctrl+O` les torna. Mentre les finestres són amagades,
les tecles van a l'intèrpret d'ordres, o al programa que s'hi executa.

![La consola: dues ordres escrites a l'indicador de l'intèrpret d'ordres, ls -l i git status --short, amb la seva sortida, i la línia d'ordres a baix](shots/console.svg)

`Shift+PgUp` i `Shift+PgDn` desplacen cap enrere pel que la consola ha mostrat, i `Shift+Up` i `Shift+Down`
el desplacen d'una línia.

Mentre un programa s'executa a la consola, rep totes les tecles, també `F1` i `F10`; primer sortiu del programa
de la manera que ell tingui.

## Una ordre en una finestra

Una ordre es pot executar en una finestra pròpia, al costat dels plafons, en lloc de a la consola. Comenceu la línia d'ordres
amb `&`, o premeu `Shift+Enter` en lloc de `Enter`.

![Un intèrpret remot en una finestra titulada ssh backup@files.example.org: la salutació del servidor i una ordre df amb la seva sortida](shots/command-window.svg)

El programa de la finestra rep totes les tecles tret de les que porten una altra finestra al davant. Quan acaba,
la finestra conserva la sortida i el títol diu com ha acabat; `Esc` o `Enter` la tanquen. Si es tanca la finestra mentre
el programa s'executa, el programa acaba.

*Utilitats > Intèrpret remot* obre en una finestra així un intèrpret d'ordres en un servidor, en un contenidor o en un dispositiu.

## Executar una ordre

*Fitxer > Executa una ordre del SO* demana una ordre en una línia que comparteix l'historial de la línia d'ordres.

- *En una finestra* l'executa en una finestra pròpia, no a la consola.
- *Ampliada* obre aquesta finestra sobre tot l'escriptori.
- *Modal* manté el teclat en aquesta finestra fins que es tanca.

## Historial d'ordres

`Alt+F8`, o *Utilitats > Historial d'ordres*, llista les ordres que heu escrit, la més recent al final.

![El quadre Historial d'ordres: sis ordres, la primera marcada com a conservada, i els botons Executa, Treu, Edita, Mata i Cancel·la](shots/command-history.svg)

- *Executa*, o `Enter`, executa l'ordre que hi ha sota el cursor.
- *Treu* la posa a la línia d'ordres sense executar-la.
- *Edita* la canvia en un quadre; l'ordre canviada passa a ser la més recent.
- *Mata*, o `Del`, la suprimeix de l'historial.

El que escriviu a la llista va a la línia *Filtre* que hi ha al damunt, i la llista només mostra les ordres que contenen el text, sense distingir majúscules; `Esc` l'esborra, i la *X* del costat també.

*Utilitats > Cerca difusa a l'historial*, `Alt+Shift+F8`, cerca amb `fzf` les ordres escrites aquí i a l'intèrpret d'ordres.

## Historials de fitxers

`Alt+PgDn` llista els fitxers visualitzats abans i `Alt+PgUp` els fitxers editats abans; són *Historial de visualització* i
*Historial d'edició* al menú *Utilitats*. *Obre* obre de nou el fitxer que hi ha sota el cursor, i *Esborra entrada*
el treu de la llista.
