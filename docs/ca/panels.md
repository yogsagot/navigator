# Plafons

El gestor de fitxers mostra dos plafons un al costat de l'altre, cadascun amb la llista dels fitxers d'un directori. Un
d'ells és l'actiu: té la barra del cursor, les ordres actuen sobre els seus fitxers i solen oferir el directori de
l'altre plafó com a lloc on posar-hi el resultat.

![Un plafó: primer els directoris, després els fitxers amb la seva mida i tres línies sobre el fitxer que hi ha sota el cursor](shots/panel.svg)

## Moure's

| Tecla | Què fa |
|---|---|
| `Tab` | Passa a l'altre plafó |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Mou el cursor |
| `Enter` | Entra en un directori o en un arxiu, executa un programa o obre un fitxer |
| `Backspace`, `Ctrl+PgUp` | Va al directori pare |
| `Ctrl+\` | Va al directori arrel |
| `Ctrl+R` | Torna a llegir el directori |
| `Alt+Backspace` | Llista els directoris on heu estat |
| `Alt+=` | Mostra el mateix directori a l'altre plafó |
| `Ctrl+U` | Intercanvia els dos plafons |

Si escriviu lletres, van a la línia d'ordres sota els plafons; vegeu [la línia d'ordres](console.md).

Un plafó torna a llegir el seu directori per ell mateix quan hi canvia alguna cosa.

## Vistes

`Ctrl+Y` recorre tres vistes d'un plafó:

![Un plafó en la vista detallada: el nom, la mida, els atributs i la data de cada fitxer en columnes](shots/panel-detailed.svg)

- *Simple*: noms i mides.
- *Detallat*: noms amb mida, atributs, propietari i data en columnes. `Alt+K` tria les columnes.
- *Llista*: només els noms, en diverses columnes.

En les vistes simple i detallada, `Left` i `Right` desplacen els noms llargs. En la vista detallada, un clic en el
títol d'una columna ordena per aquesta columna, i un segon clic inverteix l'ordre.

`Ctrl+H` mostra o amaga els fitxers ocults, i `Alt+I` mostra o amaga les línies sota la llista.

## Ordenació

`Alt+B` tria l'ordre d'un plafó: per nom, extensió, mida, hora, atributs, propietari o tipus, en qualsevol dels dos
sentits, o sense ordenar. Els directoris es llisten abans que els fitxers.

## Marcar fitxers

Les ordres actuen sobre els fitxers marcats, o sobre el fitxer que hi ha sota el cursor si no n'hi ha cap de marcat.

| Tecla | Què fa |
|---|---|
| `Ins`, o `Space` amb la línia d'ordres buida | Marca o desmarca el fitxer i baixa una línia |
| `Gray +` | Marca els fitxers que coincideixen amb una màscara |
| `Gray -` | Desmarca els fitxers que coincideixen amb una màscara |
| `Gray *` | Inverteix les marques |
| `Ctrl+A` | Ho marca tot |

Amb el ratolí, el botó del mig marca un fitxer, i si l'arrossegueu marca tots els fitxers pels quals passa. `Shift` o
`Ctrl` amb un clic esquerre marca des del cursor fins al fitxer on feu clic.

Les línies sota la llista diuen quants fitxers hi ha marcats i la seva mida total.

## Cerca ràpida

`Ctrl+S` inicia una cerca per nom: escriviu les primeres lletres i el cursor va al primer nom que comença per
elles. `Ctrl+S` un altre cop va al següent. `Esc` acaba la cerca; qualsevol altra tecla l'acaba i fa el que fa
normalment, de manera que `Enter` entra directament al directori trobat.

## Copiar amb el porta-retalls

`Ctrl+C` copia la selecció i `Ctrl+X` la retalla; `Ctrl+V` en un altre directori hi enganxa els fitxers, preguntant
com fan [Copia i mou](file-operations.md#copiar-i-moure). `Esc` oblida els fitxers. Aquestes tecles actuen sobre el
plafó mentre la línia d'ordres és buida.

## L'altre costat

El costat que no és actiu pot mostrar una altra cosa en lloc del plafó:

| Tecla | Què mostra |
|---|---|
| `Ctrl+T` | Un arbre de directoris |
| `Ctrl+Q` | Una vista ràpida del fitxer que hi ha sota el cursor |
| `Ctrl+L` | [Informació](#el-plafó-dinformació) sobre el directori, el disc i el fitxer que hi ha sota el cursor |

La mateixa tecla torna a posar el plafó. `Ctrl+F1` i `Ctrl+F2` amaguen el costat esquerre i el dret, `Ctrl+P` amaga el
costat que no és actiu, i `Alt+Left` i `Alt+Right` mouen el divisor entre els costats.

`Alt+F12` passa a les columnes Miller: una fila de columnes estretes, una per cada directori del camí, amb una vista
prèvia del que hi ha sota el cursor.

![Columnes Miller: el directori src, el directori navkit que hi ha dins amb widget.py sota el cursor, i el començament del text de widget.py](shots/miller.svg)

## El plafó d'informació

`Ctrl+L` posa informació sobre el plafó actiu en lloc de l'altre plafó, i `Ctrl+L` un altre cop torna a posar el
plafó. Segueix el plafó actiu mentre us moveu:

![El plafó d'informació: el directori i els seus totals, el fitxer sota el cursor amb el seu tipus, mida, hores, atributs, propietari i enllaços, la mida del disc, l'espai lliure i l'etiqueta, i la memòria](shots/info-panel.svg)

- el nom del directori, i quants fitxers conté i la seva mida;
- el fitxer sota el cursor: el seu tipus, mida, hores, atributs, propietari, nombre d'enllaços i inode. Una imatge,
  un so, un vídeo, un PDF i un programa en donen més: la mida en píxels, la durada, els fluxos, les pàgines o les
  biblioteques que necessita un programa. El que es mostra d'un so o d'un vídeo necessita `ffprobe` de FFmpeg;
- el sistema de fitxers on és el directori: la seva mida, l'espai lliure i el seu dispositiu o etiqueta. En un
  servidor, el servidor i com es fa la connexió; en un arxiu, l'arxiu;
- la memòria de l'ordinador, la que els programes encara poden fer servir, i la que ocupa el mateix Navigator;
- el fitxer d'informació del directori, `DirInfo` o `File_ID.DIZ`, quan n'hi ha.

Quan hi ha més del que cap, `Tab` hi porta el teclat per desplaçar-lo amb les fletxes, `PgUp` i `PgDn`; la roda del
ratolí també el desplaça. La pàgina [Plafó d'informació](settings.md#plafó-dinformació) de la configuració tria quines
línies es mostren.

## Més d'un gestor de fitxers

`Ctrl+F3` obre una altra finestra de gestor de fitxers. Vegeu [Finestres](windows.md) per passar d'una finestra a
una altra.

## Màscares de fitxers

Diversos quadres accepten una màscara de fitxers. Una màscara és un o més patrons separats per `;`, on `*` representa
qualsevol text i `?` qualsevol caràcter. Un patró que comença per `-` exclou el que coincideix amb ell, i l'últim
patró que coincideix amb un nom decideix: `*;-*.bak` és tots els fitxers excepte les còpies de seguretat.

## Opcions del plafó

`Alt+S`, o *Plafó > Configura el plafó*, determina com el plafó actiu llista els seus fitxers. Les mateixes opcions
per a cada plafó nou són a la pàgina *Predeterminats del plafó* de la [configuració](settings.md#valors-dels-plafons).

- *Ordena per* tria l'ordre: per nom, extensió, mida, hora, atributs, propietari o tipus, o sense ordenar. *Ordre
  invers* l'inverteix.
- *Mida del directori* calcula i mostra la mida de cada directori.
- *Fitxer actual*, *Fitxers seleccionats*, *Totals* i *Espai lliure* trien les línies que es mostren sota la llista.
- *Ressaltat de fitxers* acoloreix els fitxers segons el seu tipus.
- *Executables primer* i *Arxius primer* llisten aquests fitxers abans que els altres.
- *Màscara* limita el plafó als fitxers que coincideixen amb una [màscara](#màscares-de-fitxers).

## Filtre

`Alt+Del`, o *Plafó > Selecció > Filtre avançat*, tria quins fitxers mostra el plafó segons les seves extensions. El
quadre llista `*` i una màscara per a cada extensió que hi ha al directori.

![El quadre Filtre: una màscara per a cada extensió del directori, dues d'elles marcades](shots/filter.svg)

- `Space` o `Ins` marca una màscara i passa a la següent. `+` les marca totes, `-` cap, i `*` inverteix les marques.
- *Mostra* fa que el plafó mostri les màscares marcades, o la que hi ha sota el cursor si no n'hi ha cap de marcada.
- *Oculta* fa que el plafó les deixi fora.
- *Tanca* tanca el quadre. Es manté obert després de *Mostra* i *Oculta*, de manera que podeu continuar triant.

Triar `*` ho torna a mostrar tot.

## Cerca de fitxers

`Alt+F7`, o *Fitxer > Cerca*, cerca fitxers pel nom i pel que contenen.

![El quadre Cerca fitxers: una màscara de fitxers, el text a cercar, opcions i l'abast](shots/find-file.svg)

- *Màscara* és quins noms cal cercar. Una paraula sola, sense `*` ni punt, troba tots els noms que comencen per ella.
- *Text a cercar* limita la cerca als fitxers que contenen el text. Deixeu-lo buit per cercar només pel nom.

### Opcions

- *Cerca avançada* aplica també els límits establerts amb el botó *Avançada*.
- *Distingeix majúscules* diferencia les majúscules de les minúscules en el text.
- *Cerca recursiva* cerca també als subdirectoris.
- *Paraules senceres* deixa de banda el text que és part d'una paraula més llarga.
- *Expressió regular* llegeix el text com una expressió regular, aplicada a través de les línies.

### Abast

- *Tot el disc* cerca a tot el disc on és el plafó.
- *Directori actual* cerca al directori del plafó.
- *Totes les unitats* cerca a tots els discs.

### Els resultats

Els fitxers trobats es llisten al plafó, amb el títol *Cerca:* i la màscara. Hi podeu visualitzar, editar, copiar i
suprimir fitxers com qualsevol altre; la línia sota el plafó diu a quin directori és cadascun. `Enter` sobre `..`
torna al directori des del qual heu cercat.

### Cerca avançada

El botó *Avançada* estableix límits que s'apliquen mentre *Cerca avançada* és marcada:

- *Data posterior a* i *Data anterior a* limiten els fitxers segons quan es van canviar. Les dates s'escriuen
  any-mes-dia, com `2026-01-31`.
- *Mida major que* i *Mida menor que* els limiten per la mida.
- *Tipus* els limita a executables, enllaços simbòlics, fitxers ocults, fitxers de només lectura o enllaços trencats.

*Neteja-ho tot* elimina tots els límits.

### Canvia en fitxers

`Alt+Shift+F7` obre el mateix quadre amb una línia més, *Canvia per*. Troba els fitxers de la mateixa manera i
canvia el text en cadascun d'ells.

## Crea un fitxer de llista

`Alt+L`, o *Plafó > Crea un fitxer de llista*, escriu els noms dels fitxers marcats en un fitxer de text.

![El quadre Crea un fitxer de llista: el nom de la llista, una acció per a cada fitxer i dues opcions](shots/make-list.svg)

- *Nom* és el fitxer que s'escriu. Si ja existeix, es pregunta si cal substituir-lo o afegir-hi al final.
- *Acció*, quan s'omple, converteix la llista en un script: una línia per fitxer, amb el nom del fitxer posat dins del
  text que doneu. Diverses línies per fitxer se separen amb `;`.
- *Desa els camins al fitxer de llista* escriu el camí complet de cada fitxer, no només el nom.
- *Decideix els camins automàticament* escriu un camí només per a un fitxer que no és al directori del fitxer de
  llista mateix.

En una acció, això representa parts del nom de cada fitxer:

| Escriviu | Esdevé |
|---|---|
| `!` | El nom sense l'extensió |
| `.!` | L'extensió, amb el seu punt |
| `!\` | El directori del fitxer, acabat en `/` |
| `!/` | El directori del fitxer, sense la `/` final |
| `!!` | Un `!` |

Una acció sense cap d'aquests rep el nom del fitxer afegit al final: `cp` esdevé `cp name`.

## Selecciona un grup

`Gray +` marca els fitxers del plafó que coincideixen amb una [màscara de fitxers](#màscares-de-fitxers), i `Gray -` els
desmarca. També són *Selecciona un grup* i *Desmarca un grup* al menú *Plafó*.

![El quadre Selecciona, amb una màscara de fitxers i l'opció Excepte la màscara](shots/select-group.svg)

*Excepte la màscara* inverteix la màscara: es marquen o es desmarquen els fitxers que no coincideixen amb ella.

## Configuració de columnes

`Alt+K`, o *Plafó > Configura les columnes*, tria què mostra la vista detallada al costat de cada nom: *Mida*,
*Atributs*, *Enllaços*, *Propietari* i *Data*.

![El quadre Configuració de columnes, amb Mida i Data marcades](shots/columns-setup.svg)

- *OK* mostra les columnes que són marcades.
- *Breu* mostra només els noms.
- *Complet* mostra totes les columnes excepte *Enllaços*.

Les columnes amb què comença un plafó nou són a la pàgina [Columnes](settings.md#columnes) de la configuració.

## Cerca duplicats

*Plafó > Cerca duplicats* cerca sota el directori del plafó fitxers amb el mateix contingut i els llista al plafó,
com fa una cerca.

![El quadre Cerca duplicats: una màscara de fitxers per a imatges, una mida mínima i Cerca als subdirectoris marcat](shots/find-duplicates.svg)

- *Màscara* tria quins fitxers es comparen.
- *Mida mínima* deixa fora els fitxers més petits.
- *Cerca als subdirectoris* cerca també als directoris de sota.

Els grups que malgasten més espai van primer, i els fitxers d'un grup es mantenen junts sigui quin sigui l'ordre del
plafó. No es marca res: marqueu les còpies que no voleu i esborreu-les amb `F8`. Els enllaços simbòlics s'ignoren, i
dos noms enllaçats de manera forta d'un mateix fitxer no compten com a duplicats.

## Ordre al plafó

`Alt+Y`, o *Plafó > Ordre al plafó*, executa una ordre de l'intèrpret al directori del plafó i mostra com a llista del
plafó els fitxers que imprimeix, un nom de fitxer per línia. Serveix per a ordres que responen «quins fitxers?»:

![El quadre Ordre al plafó amb git ls-files --modified escrit](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Una línia d'ordres que comença per `|` fa el mateix sense el quadre.

## Historial de directoris

`Alt+BkSp`, o *Plafó > Historial de directoris*, llista els directoris on han estat els plafons, l'últim primer.
*Vés a* obre al plafó actiu el que hi ha sota el cursor, i *Esborra entrada* el treu de la llista.

![El quadre Historial de directoris: set directoris, l'últim visitat primer, i els botons Vés a, Esborra entrada i Cancel·la](shots/directory-history.svg)

## Recordar un directori

*Plafó > Recorda per a aquest directori* conserva l'ordre, la vista i la màscara de fitxers que el plafó mostra ara, i
els fa servir sempre que un plafó és en aquest directori. *També subdirectoris* mostra de la mateixa manera tots els
directoris de sota, tret que n'hi hagi un de recordat per ell mateix.

*Llista de directoris recordats* mostra els directoris recordats. `Enter` va a un, i `Del` l'oblida.
