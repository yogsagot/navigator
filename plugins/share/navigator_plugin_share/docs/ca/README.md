# Compartició web

El connector Compartició web envia fitxers a un telèfon, una tauleta o un altre ordinador de la mateixa xarxa, sense
cables, núvol ni aplicacions: Navigator ofereix els fitxers en una pàgina web temporal, i l'altre dispositiu l'obre
escanejant un codi QR.

## Compartir

Seleccioneu fitxers (i directoris) i trieu `Utilitats > Connectors > Compartició web...`, o *Comparteix a la xarxa...*
al menú contextual (sota *Connectors*). S'obre una finestra amb:

- un codi QR: escanegeu-lo amb la càmera del telèfon per obrir la pàgina;
- l'adreça, per escriure-la al navegador d'un altre ordinador (*Copia l'adreça* la posa al porta-retalls);
- quantes vegades s'ha baixat alguna cosa, al títol i al costat de l'adreça.

La pàgina mostra el que es comparteix: cada fitxer per baixar, cada directori com un zip del que conté i, si n'hi ha
més d'un, tot plegat com un sol zip. Tanqueu la finestra, o premeu *Atura*, per acabar la compartició; també acaba quan
Navigator es tanca. Mentre comparteix, podeu continuar treballant a Navigator.

## El que convé saber sobre la seguretat

- L'adreça conté un codi aleatori. Un dispositiu sense el codi —o amb un d'equivocat— rep *not found*, i mai no
  s'ofereix res més: només el que heu seleccionat, mai altres fitxers de l'ordinador. Un enllaç dins d'un directori
  compartit que en surt queda fora del seu zip.
- La compartició és només a la xarxa local, i dura només mentre la seva finestra és oberta.
- La pàgina és HTTP simple, no HTTPS: qualsevol de la mateixa xarxa que vegi l'adreça podria obtenir els fitxers.
  Feu-la servir en una xarxa de confiança (a casa, no a la Wi-Fi d'una cafeteria).
- Un tallafoc d'aquest ordinador pot impedir l'accés als altres dispositius: permeteu el port que surt a l'adreça, o
  fixeu un port (vegeu més avall) i permeteu-lo.

## Rebre fitxers

Amb `allow_upload` activat, la pàgina també té *Send files here* (envieu fitxers aquí): els fitxers enviats des del
telèfon arriben al directori del plafó, amb els seus propis noms (numerats si el nom ja és ocupat), cadascun no més gran
que el límit. Desactivat al principi.

## Paràmetres

A `navigator.ini`, sota `[plugin_share]`:

| Paràmetre | Què fa |
|---|---|
| `allow_upload` | La pàgina accepta els fitxers que s'hi envien (desactivat al principi) |
| `max_upload_mib` | El fitxer més gran que es pot enviar, en MiB (2048) |
| `address` | L'adreça on es comparteix; buida, l'adreça d'aquest ordinador a la xarxa local |
| `port` | El port; 0 (al principi), qualsevol de lliure |

El codi QR necessita el paquet de Python `segno`; sense ell, la finestra només mostra l'adreça.
