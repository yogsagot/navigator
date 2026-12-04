# Quadres de diàleg

Un quadre de diàleg reté el teclat fins que el tanqueu.

## Tecles en un quadre de diàleg

| Tecla | Què fa |
|---|---|
| `Tab`, `Shift+Tab` | Va al control següent o a l'anterior |
| `Alt` i una lletra ressaltada | Va al control amb aquesta lletra |
| `Enter` | Prem el botó per defecte, el marcat amb fletxes |
| `Esc` | Tanca el quadre sense fer res |
| `Space` | Marca una casella, o tria un botó d'opció |
| `Down` en una línia amb un `↓` al costat | Obre l'historial de la línia |
| `F1` | Mostra l'ajuda d'aquest quadre |

En una llista d'historial, `Enter` pren una entrada i `Del` l'oblida.

## Triar un fitxer

Diverses ordres demanen un fitxer amb el mateix quadre: el nom en una línia, i a sota els fitxers i els directoris del
lloc que es mira.

![El quadre Obre un fitxer: una línia per al nom, els directoris a l'esquerra i els fitxers a la dreta](shots/file-dialog.svg)

- *Nom* és el nom del fitxer. Podeu escriure un camí sencer. Un nom amb `*` o `?`, o el nom d'un directori, llista
  aquests fitxers en lloc de triar-ne un.
- *Fitxers* llista els fitxers que coincideixen. Si hi escriviu lletres, troba un nom que comença per elles.
- *Directoris* llista els directoris; `Enter` sobre un hi entra.
- El plafó de baix mostra el camí, i la mida i la data del fitxer que hi ha sota el cursor.
- *OK*, o `Enter` sobre un fitxer, el tria.

`Left` i `Right` passen entre les llistes i els botons.
