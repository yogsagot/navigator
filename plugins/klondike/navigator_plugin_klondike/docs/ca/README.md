# Solitari Klondike

El solitari per a un sol jugador. Trieu `≡ > Jocs > Solitari Klondike`.

## Les regles

La baralla es reparteix en set columnes, amb l'última carta de cadascuna cara amunt; la resta és el munt, a dalt a
l'esquerra. Porteu les 52 cartes a les quatre bases de dalt a la dreta: cadascuna comença amb un as i puja en un sol
pal fins al rei.

- A les columnes, una carta va sobre una de rang immediatament superior de l'altre color (un 7 vermell sobre un 8
  negre). Una escala feta així es mou sencera.
- Una columna buida només admet un rei (amb tot el que hi hagi construït a sobre).
- Quan es treuen les cartes cara amunt d'una columna, la carta de sota es gira cara amunt.
- El munt reparteix al descart del costat, una carta alhora o tres (vegeu Configura); només es pot jugar la carta de
  dalt del descart. Quan el munt és buit, recupera el descart i torna a repartir.

## Com es juga

Amb el ratolí: feu clic en una carta per agafar-la, juntament amb les cartes que té a sobre; feu clic en una pila per
deixar-les-hi. Un clic al munt roba. Un doble clic envia una carta a la seva base.

| Tecla | Què fa |
|---|---|
| `Left`, `Right` | Mou el cursor de pila en pila |
| `1`–`7` | Va a aquella columna |
| `Up`, `Down` | En una columna, la carta que s'agafarà (i amb ella les de sota) |
| `Enter` | Agafa, o deixa a la pila del cursor |
| `Esc` | Torna a deixar el que heu agafat (si no hi ha res agafat: tanca la finestra) |
| `Space` | Roba del munt |
| `F`, `Ins` | Envia la carta del cursor a la seva base |
| `Ctrl+Z`, `Alt+Backspace` | Desfés |
| `F3` | Posa la resta: quan totes les cartes són cara amunt, tot el que queda puja tot sol |
| `F2` | Nova partida |
| `F4` | Resultats |
| `F5` | Configura |

El que heu agafat es mostra en groc. Les cartes cara avall d'una columna es pleguen en una sola carta amb el seu nombre
a sobre. Els moviments i el temps es mostren damunt de la taula; el rellotge comença amb el vostre primer moviment i
s'atura mentre sou en una altra finestra.

## Rècord

Per a cada manera de robar: les partides jugades i guanyades, la victòria més ràpida i la victòria amb menys
moviments. Una partida compta com a jugada un cop hi heu fet un moviment.

## Configura

Roba: una carta alhora o tres cartes alhora (més difícil). D'acord torna a repartir. Es desa a `navigator.ini` com a
`draw` sota `[plugin_klondike]`.
