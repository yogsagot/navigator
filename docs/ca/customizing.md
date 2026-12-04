# Tecles i colors

## Dreceres de teclat

*Opcions > Configuració > Dreceres de teclat* canvia quina tecla fa què. Les tecles es llisten en seccions, una per
a cada lloc on actuen: a tot arreu, el gestor de fitxers, l'editor, el visualitzador, els quadres de diàleg, etc.

![El quadre Dreceres de teclat: les seccions a l'esquerra, les ordres d'una amb les seves tecles, i els botons a la dreta](shots/key-bindings.svg)

Trieu una ordre i premeu la tecla que hi voleu.

*Desa* escriu el conjunt sencer en un fitxer, i *Carrega* en llegeix un. Navigator ve amb quatre conjunts: el seu per
defecte, i conjunts segons WordStar, DOS Navigator 1.51 i Emacs.

Les dreceres es guarden a `keybindings.ini` al directori de configuració. Les tecles que mouen el cursor en llistes i
en text són fixes.

## Colors

*Opcions > Colors* canvia els colors del tema en ús.

![El quadre Colors: el grup Plafó de fitxers triat, els seus elements, els colors de primer pla i de fons, els atributs i una mostra del text](shots/colors.svg)

- *Grup* i *Elem.* trien què s'acoloreix.
- *Primer pla* i *Fons* trien entre els setze colors; les línies del costat accepten qualsevol color, com a nom o
  com a `#rrggbb`.
- Les cinc caselles fixen negreta, atenuat, cursiva, subratllat i invers. Una casella que mostra `?` deixa
  l'atribut tal com l'hereta l'element.

La pantalla us segueix mentre ho canvieu. *OK* conserva els canvis per a aquest tema; *Cancel·la* ho torna tot al lloc.

*Desa la paleta* desa els colors com un tema propi, que `--theme` i *Carrega la paleta* troben després. *Carrega la
paleta* pren els colors d'un altre tema.

Per fer servir un altre tema, inicieu Navigator amb `--theme NAME`; `--list-themes` els nomena.
