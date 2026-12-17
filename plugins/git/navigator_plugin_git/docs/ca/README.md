# Git

El connector git porta git a Navigator: l'estat de cada fitxer i la branca als plafons, i les eines de git de PyCharm
-- l'historial d'un dipòsit amb les seves branques, una finestra per preparar i fer commit dels canvis, i el quadre de
branques. Treballa sobre el dipòsit on és el plafó actiu i executa ell mateix l'ordre `git`, de manera que només
necessita git instal·lat.

| Ordre | Tecla | Què obre |
|---|---|---|
| `Utilitats > Connectors > Git > Historial` | `Ctrl+Shift+G` | [L'Historial](#lhistorial) |
| `Utilitats > Connectors > Git > Commit...` | `Alt+Shift+G` | [La finestra de commit](#la-finestra-de-commit) |
| `Utilitats > Connectors > Git > Branques...` | `Ctrl+Shift+B` | [Branques](#branques) |

Una tecla que ja fa servir un altre connector o les vostres pròpies dreceres de teclat queda lliure; `Opcions >
Configuració > Dreceres de teclat` mostra les tecles de les finestres sota *Historial de Git* i *Commit de Git*. Fora
d'un dipòsit les ordres apareixen en gris, i el menú en diu el motiu. El menú contextual d'un fitxer en un plafó (sota
*Connectors*) té *Git: historial d'aquest fitxer*, que obre l'Historial només d'aquell fitxer.

## L'Historial

Les branques són a l'esquerra: *Totes les branques*, la que està agafada (*HEAD*), les locals, les remotes agrupades
per remot, i les etiquetes. `Enter` sobre una mostra el seu historial.

Els commits són a la dreta, el més nou primer, cadascun amb el graf de commits, les branques i etiquetes que hi
apunten, l'assumpte, l'autor, la data i el hash curt. El que s'escriu va a la línia *Filtre* de sobre, que conserva els
commits l'assumpte, autor o hash dels quals contingui cada paraula escrita. L'Historial llegeix tants commits com diu
`Opcions > Configuració general > Git` (1000 al principi).

Sota els commits hi ha el que és sota el cursor (el seu hash, autor, data i missatge sencer) i els fitxers que va
canviar. `Enter` o `F3` sobre un fitxer el mostra al costat de la seva versió d'abans del commit.

| Tecla | Què fa |
|---|---|
| `Tab`, `Shift+Tab` | Passa entre les branques, els commits i els fitxers |
| `Enter` | Sobre una branca, mostra el seu historial; sobre un commit, va als seus fitxers; sobre un fitxer, mostra els seus canvis |
| `F3` | El fitxer sota el cursor al costat de la seva versió d'abans del commit |
| `Ctrl+A` | L'historial de totes les branques |
| `Ctrl+R` | Torna a llegir el dipòsit |
| `Esc` | Tanca la finestra |

## La finestra de commit

Els canvis de l'arbre de treball, sota *Conflictes*, *Preparats*, *Canvis* i *Sense seguiment*, cada fitxer amb la
lletra que li donen els plafons: `M` modificat, `A` afegit, `D` suprimit, `R` reanomenat, `?` sense seguiment, `U` en
conflicte. Un fitxer canviat tant en allò preparat com després apareix dues vegades.

| Tecla | Què fa |
|---|---|
| `Space`, `Ins` | Prepara el fitxer sota el cursor, o el treu de la preparació si ja està preparat; sobre la capçalera d'un grup, tot el grup. Preparar un fitxer en conflicte el marca com a resolt |
| `Gray +`, `Gray -` | Prepara tots els canvis, ho treu tot de la preparació |
| `Enter`, `F3` | El fitxer al costat de la seva altra versió: un fitxer preparat al costat del de HEAD, els altres al costat del preparat |
| `F4` | Edita el fitxer |
| `Ctrl+Enter` | Fa el commit |
| `Ctrl+R` | Torna a llegir l'arbre de treball |

Escriviu el missatge a la línia *Missatge*, o sencer a l'editor de Navigator amb *Missatge...*: deseu-lo allà, i la
finestra el recupera. Marqueu *Esmena* per canviar l'últim commit en lloc de fer-ne un de nou; aleshores un missatge
buit s'omple amb el de l'últim commit. *Commit* és en gris fins que hi ha alguna cosa preparada i un missatge.
*Reverteix...* desfà els canvis del fitxer sota el cursor (o de tot un grup, sobre la seva capçalera) després de
preguntar-ho; els fitxers que git no segueix no es toquen.

La finestra torna a llegir l'arbre de treball cada vegada que Navigator desa un fitxer o acaba de copiar, moure o
suprimir.

Altres connectors poden afegir maneres d'escriure el missatge al menú *Git* de la finestra: *Suggereix un missatge
(Assistent)...* del connector assistant n'escriu un a partir del que està preparat.

## Branques

Un quadre de les branques: la que està agafada n'és el títol, després *Nova branca...*, *Canvia a una etiqueta o
revisió...*, les branques locals i les remotes. En triar una branca s'obre el que s'hi pot fer:

- *Canvia-hi* hi canvia. Una branca remota s'agafa com una nova branca local que la segueix.
- *Nova branca des de...* crea una branca que comença allà i hi canvia.
- *Fusiona a l'actual* la fusiona a la branca agafada. Quan la fusió s'atura per conflictes, un quadre ho diu:
  resoleu-los, prepareu els fitxers a la finestra de commit i feu el commit.
- *Reanomena...* reanomena una branca local.
- *Suprimeix* suprimeix una branca local després de preguntar-ho. Una branca els commits de la qual no són a cap altra
  branca només se suprimeix després d'una segona pregunta.

Quan git s'hi nega (per exemple, per canvis a l'arbre de treball que un canvi de branca sobreescriuria), es mostra el
seu propi missatge. Després de cada canvi, els plafons i les finestres obertes del connector tornen a llegir el
dipòsit.

## Estat als plafons

En un arbre de treball de git, cada fitxer i directori que llista un plafó acaba amb una lletra, amb els colors de les
entrades *VCS* d'`Opcions > Colors`:

| Lletra | Significat |
|---|---|
| `M` | Modificat |
| `A` | Afegit (preparat) |
| `D` | Suprimit |
| `R` | Reanomenat o copiat |
| `?` | Sense seguiment |
| `!` | Ignorat |
| `U` | No fusionat: un conflicte per resoldre |

Un directori pren la lletra més forta del que ha canviat a sota seu (`U`, després `M`, `D`, `R`, `A`, `?`); un fitxer
ignorat no diu res del seu directori. El títol del plafó indica la branca i quant va per davant i per darrere de la seva
branca upstream (`main ↑2↓1`; un HEAD separat mostra el seu commit), i l'indicador de funció del títol diu el mateix
amb paraules. La branca cedeix el lloc abans que el camí quedi massa retallat per llegir-lo.

Git es llegeix després de cada llistat, en el fil propi del connector, de manera que un `git status` lent no atura
mai un plafó. Amb *Actualitza plafons automàt.* activat (`Opcions > Gestor de fitxers > Configura`), un `git add`
o un `git commit` fet fora de Navigator es veu de seguida. Només es llegeix el disc local, mai un arxiu ni un llistat
*Cerca:*.

## Configuració

`Opcions > Configuració general > Git`:

| Paràmetre | Què fa |
|---|---|
| *Commits llegits alhora* | Quants commits llegeix l'Historial |
| *Dibuixa el graf de commits* | El graf al costat dels assumptes |
| *Obre l'historial amb totes les branques* | L'Historial comença amb l'historial de totes les branques; si no, amb la branca agafada |
| *Estat de Git* | La lletra de cada fitxer i la branca als plafons ([Estat als plafons](#estat-als-plafons)) |
