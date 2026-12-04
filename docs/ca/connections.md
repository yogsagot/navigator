# Connexions

Com es posa un plafó en un servidor, i com es conserven les connexions que useu. Què és cada mena de lloc, i les
altres maneres d'arribar-hi, són a [Llocs que no són el disc](drives.md).

## El gestor d'enllaços

Cada entrada d'*Utilitats > Enllaç*, com *SSH (SFTP)* (`Alt+F11`), obre a l'esquerra les connexions conservades per
a aquell protocol i a la dreta les línies d'una connexió.

![El quadre d'enllaç SSH: tres connexions desades a l'esquerra, el nom, el servidor, l'usuari, el port i el directori de la primera a la dreta](shots/link-manager.svg)

- El quadre s'obre amb les línies buides. Ompliu-les i premeu *Connecta* per a una connexió que no es conserva.
- Trieu una connexió sota *Desats* per posar-la a les línies. Un doble clic s'hi connecta.
- *Nou* crea una connexió conservada, amb un nom que podeu sobreescriure. *Desa* conserva el que heu canviat; una
  connexió canviada es marca amb `*`, i en sortir-ne se us pregunta si cal desar-la. *Suprimeix* elimina la
  connexió.
- *Connecta* envia el plafó actiu allà. Des d'*Utilitats > Intèrpret remot* obre un intèrpret en una finestra.

Les línies són les d'[una connexió](#una-connexió). Cadascuna recorda què contenia abans; `Down` en una línia n'obre
l'historial.

El gestor SSH en té tres més:

- *Opcions d'ssh* es passen a `ssh` quan s'obre un intèrpret remot.
- *Reenviaments* defineix els [reenviaments de port](#reenviaments-de-port) de la connexió.
- *Copia la clau* posa una de les vostres claus públiques al servidor, de manera que les connexions posteriors no
  necessitin contrasenya.

*Configura* del gestor rclone executa `rclone config` per configurar els remots.

## Una connexió

![El quadre d'enllaç SSH omplert: servidor, usuari, port, directori i nom, i Desa a la llista d'enllaços](shots/connect.svg)

| Línia | Què és |
|---|---|
| *Servidor* | El nom o l'adreça del servidor. Per a SSH, funciona un nom `Host` de `~/.ssh/config`, i el que diu el fitxer omple un usuari i un port que s'han deixat buits |
| *Usuari* | L'usuari amb què es connecta |
| *Port* | El port, quan no és el habitual del protocol |
| *Directori* | On comença el plafó al servidor |
| *Nom* | El nom amb què es conserva la connexió |

Les línies difereixen una mica entre protocols: una connexió FTP té *Xifra amb TLS*, que la fa FTPS, i un lloc
GVfs/KIO només té un *Nom* i un *URI*.

*Desa a la llista d'enllaços* desa la connexió amb el seu nom, per tornar-s'hi a connectar en un sol pas.

## Contrasenyes i frases de pas

La contrasenya d'un servidor, o la frase de pas d'una clau privada, es demana quan la connexió en necessita una.
*Desa a l'anell de claus* la recorda a l'anell de claus de l'escriptori, de manera que no es torna a demanar. Només
es mostra on hi ha un anell de claus on conservar-la.

## Una clau de servidor desconeguda

La primera vegada que us connecteu a un servidor SSH, la seva clau de servidor no és a `~/.ssh/known_hosts`, i se us
pregunta si voleu continuar, com ho fa `ssh`.

![La pregunta Servidor SSH desconegut: el servidor, el tipus de clau i l'empremta, i els botons Accepta, Desa i Cancel·la](shots/host-key.svg)

- *Accepta* confia en la clau només per a aquesta connexió.
- *Desa* també l'escriu a `~/.ssh/known_hosts`, de manera que no se us torna a preguntar.
- *Cancel·la* no es connecta.

Compareu l'empremta mostrada amb una que hàgiu rebut de l'administrador del servidor abans d'acceptar.

## Reenviaments de port

*Reenviaments* al gestor SSH llista els reenviaments de port d'una connexió. *Afegeix*, *Edita* i *Suprimeix* canvien
la llista, que es conserva amb la connexió quan la deseu.

![El quadre Reenviaments de port: dos reenviaments locals, un de remot i un de dinàmic SOCKS, amb Afegeix, Edita i Suprimeix](shots/port-forwards.svg)

| Tipus | Què fa |
|---|---|
| *Local (-L)* | Un port d'aquesta màquina porta a la destinació, abastada des del servidor |
| *Remot (-R)* | Un port del servidor porta a la destinació, abastada des d'aquesta màquina |
| *Dinàmic, SOCKS (-D)* | Un port d'aquesta màquina és un servidor intermediari SOCKS a través del servidor |

*Adreça d'escolta* i *Port d'escolta* són l'extrem que espera connexions, i *Servidor destí* i *Port de destinació*
on s'envien. Un reenviament dinàmic no té destinació.

## Enllaços desats

*Utilitats > Enllaços desats* llista les connexions conservades de tots els protocols en un sol quadre. *Connecta*
obre la que hi ha sota el cursor, *Edita* la canvia, *Afegeix* en crea una de nova i *Suprimeix* l'elimina. Els
canvis es conserven quan sortiu amb *OK*.

![El quadre Enllaços desats: cinc connexions sobre SFTP, FTP, SMB i S3, cadascuna amb el seu nom, protocol i servidor](shots/saved-links.svg)

*Utilitats > Desconnecta*, `Alt+H`, tanca una connexió; un plafó que la mostrava torna al disc.
