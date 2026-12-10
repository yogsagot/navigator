# Projectes

![Un projecte: l'arbre de la seva carpeta a l'esquerra, dos fitxers en pestanyes, i el text del segon](shots/project.svg)

*Fitxer > Projectes > Obre...* tria una carpeta d'un [arbre](../trees.md#canvia-de-directori) i l'obre com a projecte: una
finestra d'editor amb els fitxers de la carpeta en un arbre a l'esquerra i una pestanya per a cada fitxer obert a sobre
del text. La carpeta pot ser al disc o a qualsevol lloc on arribi un plafó, com un servidor SFTP, un arxiu o un
contenidor; un fitxer d'una altra unitat s'obté i es torna a posar en desar-lo, com fa `F4` allà.

| Tecla o ratolí | Què fa |
|---|---|
| `Enter` o un doble clic en un fitxer de l'arbre | L'obre en una pestanya, o en porta endavant la pestanya |
| `Enter` en un directori, `+`, `-` | Obre o tanca la branca |
| `Alt+F1` | Passa entre l'arbre i el text |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | La pestanya següent, la d'abans |
| Un clic en una pestanya | En mostra el fitxer |
| Un clic en el `×` d'una pestanya | La tanca; primer pregunta si el text s'ha canviat |
| Arrossegar una pestanya | La mou al llarg de la franja |
| Un clic dret en una pestanya | *Tanca*, *Tanca-ho tot*, *Tanca les altres* |
| Arrossegar la línia entre l'arbre i el text | Fa l'arbre més ample o més estret; un doble clic el torna on era |
| `Ctrl+R`, `Ctrl+H` a l'arbre | Torna a llegir l'arbre; mostra o amaga els fitxers amb punt |

Cada pestanya conserva el seu propi cursor, bloc, marques i desfer, i `F2`, la cerca i el menú *Editor* actuen sobre la
pestanya mostrada. `Ctrl+F2` desa totes les pestanyes canviades. Tancar la finestra pregunta per cada fitxer canviat per
torn.

*Fitxer > Projectes > Llista...* llista els projectes oberts abans, el més nou primer, com ho fa la llista de fitxers
editats abans (`Space` en fixa un, `Delete` l'oblida). Un projecte s'obre de nou tal com el vau deixar: les pestanyes, la
mostrada, el lloc de cada fitxer, l'amplada de l'arbre i les seves branques obertes. Els cinc últims projectes oberts
també són llistats al final del mateix menú *Projectes*, numerats de `1` a `5`.
