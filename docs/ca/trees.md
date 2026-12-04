# Arbres de directoris

Un arbre mostra els directoris amb els que hi ha dins sagnats a sota.

| Tecla | Què fa |
|---|---|
| `Up`, `Down` | Mou el cursor |
| `Right` | Obre el directori i hi entra |
| `Left` | Va al directori on és |
| `+`, `-` o `Space` | Obre o tanca el directori |
| `*` | Obre tots els directoris |
| `Enter` | Tria el directori |
| `Ctrl+S` | Cerca: escriviu el començament d'un nom; `/` continua dins del directori trobat |

Un arbre mostra els directoris ocults quan el plafó els mostra (`Ctrl+H`).

## L'arbre al costat d'un plafó

`Ctrl+T` posa un arbre en lloc del plafó que no és actiu. Segueix el plafó actiu, i el plafó el segueix a ell: si
poseu el cursor sobre un directori de l'arbre, el plafó mostra aquest directori. Si *Canvi automàtic de directori* no
és marcat a la pàgina [Plafons de fitxers](settings.md#plafons-de-fitxers) de la configuració, només ho fa `Enter`.

![L'arbre de directoris en lloc d'un plafó, amb el camí del directori i el recompte dels seus fitxers a sota](shots/tree-panel.svg)

## Canvia de directori

`Alt+T` obre un arbre en un quadre per triar el directori del plafó actiu. *MkDir* crea un directori sota el cursor, i
*Rellegeix* torna a llegir l'arbre.

![El quadre Tria un directori: l'arbre a l'esquerra amb el cursor sobre src, i els seus botons a la dreta](shots/change-directory.svg)

## La finestra d'arbre

![La finestra Arbre de directoris: els directoris del projecte, src obert i sota el cursor, i el nombre de fitxers que conté i la seva mida a baix](shots/tree-window.svg)

*Disc > Arbre de directoris* obre l'arbre en una finestra pròpia a l'escriptori, que continua oberta mentre
treballeu en una altra cosa. `Enter` sobre un directori hi envia el plafó actiu del gestor de fitxers actiu. La
finestra té el seu propi menú *Arbre*, amb *Rellegeix* (`Ctrl+R`), *Cerca ràpida* (`Ctrl+S`) i *Tanca*; `Esc` també
la tanca.

## Mides dels directoris

*Disc > Mida dels directoris* mesura el directori del plafó actiu i en llista el contingut per mida, per veure què
ocupa l'espai.

![La finestra Mida dels directoris: la mida de cada entrada, la seva part com a barra, i quantes entrades conté, les més grans primer](shots/directory-sizes.svg)

| Tecla | Què fa |
|---|---|
| `Enter`, `Right` | Entra en un directori |
| `Backspace`, `Left` | Torna a sortir |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Ordena per nom, mida, nombre d'entrades; un altre cop inverteix |
| `Ctrl+A` | Canvia entre la mida del contingut i l'espai ocupat al disc |
| `F8`, `Del` | Esborra, com en un plafó |
| `Ctrl+R` | Mesura un altre cop |
