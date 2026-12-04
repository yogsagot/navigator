# Treballar com a root

Quan un pas al vostre disc es rebutja perquè no teniu el permís, Navigator pot tornar-lo a fer com a root. Us demana
la contrasenya mitjançant `sudo`, o deixa que `pkexec` la demani. La contrasenya no es conserva, però l'accés root es
manté obert uns minuts després de l'últim pas, i es tanca quan Navigator se surt.

## La pregunta Com a root

Quan es rebutja copiar, moure, suprimir, reanomenar, crear un directori o un enllaç, canviar atributs, desar a
l'editor o llegir un fitxer, el missatge ofereix *Com a root*: al costat d'*Omet* i *Cancel·la* quan hi ha més
fitxers amb què continuar, com en copiar o suprimir, i només al costat de *Cancel·la* en els altres casos. Trieu-ho,
doneu la contrasenya, i el pas es torna a fer com a root, i també tots els passos posteriors de la mateixa operació,
sense tornar a preguntar.

Entrar en un directori que no podeu llegir fa la mateixa pregunta. Si es respon, el plafó llista el directori com a
root: el seu camí es mostra com a `root:///path`, i copiar, suprimir, veure, editar i la resta funcionen allà com a
qualsevol altre lloc. Les ordres que s'executarien com a vosaltres i no com a root, com *Al plafó* i *Mostra els
enllaços forts*, hi apareixen en gris. Pujar a un directori que podeu llegir torna el plafó al disc.

## Accés root

*Utilitats > Eleva a accés root* demana la contrasenya una vegada i manté l'accés root obert: mentre no es tanqui,
un directori que no podeu llegir s'obre com a root sense preguntar, i la [consola](console.md) executa un intèrpret
root que segueix el plafó. Mentre és obert, *ROOT* es mostra a la barra de menús al costat del rellotge, i a la barra
de tecles quan la barra de menús és amagada o la consola és visible.

*Utilitats > Tanca l'accés root* -- la mateixa entrada, reanomenada mentre l'accés root és obert -- o un clic damunt
*ROOT* el tanca: els plafons que navegaven com a root tornen al disc, i la consola torna al vostre propi intèrpret.

L'accés root també es tanca sol quan no s'ha usat durant un temps, i sempre quan Navigator se surt.

## Configuració

A la pàgina [Sistema](settings.md#sistema) de la configuració:

- *Accés root* tria com esdevenir root: *Auto* usa `sudo`, i si no `pkexec`; *sudo* i *pkexec* usen aquell
  únicament; *No ho ofereixis* ho desactiva. Amb *No ho ofereixis*, o sense cap dels dos programes instal·lat, res no
  ofereix *Com a root*.
- *Mantén root obert* és quants minuts l'accés root es manté obert després de l'últim pas. Amb `0` es tanca tan bon
  punt acaba cada operació.

Si Navigator ja s'executa com a root, no s'ofereix res: cada pas és de root.
