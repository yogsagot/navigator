# Client IRC

![La finestra d'una xarxa IRC: una pestanya per al seu estat, una per a cada canal i cada conversa privada, les línies d'un canal amb els membres al costat, i la línia on s'escriu](shots/irc-channel.svg)

El client IRC parla IRC com ho fa mIRC: una finestra per a cada xarxa, amb una pestanya per a l'estat de la xarxa i
una per a cada canal i cada conversa privada (una *query* a IRC). Els membres d'un canal es llisten al costat de les
seves línies, i el que s'escriu a la línia de baix es diu a la pestanya visible, o s'executa si és una `/command`.
*Utilitats > Connectors > Client IRC* té:

| Element | Què fa |
|---|---|
| *Connecta...* | Una xarxa desada, o un servidor escrit (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) amb el sobrenom que s'ha de fer servir |
| *Xarxes...* | Les xarxes desades: els seus servidors, sobrenoms, contrasenyes i els canals on entren |
| *Transferències* | Els fitxers rebuts i enviats per DCC, com va cadascun o com ha acabat |

Una xarxa ja oberta es porta al davant en lloc d'obrir-se una altra vegada. A un servidor escrit sense port s'hi
arriba amb TLS al 6697; `+` davant d'un port demana TLS en aquest port, i el 6697 i el 7000 sempre en tenen.

## La finestra d'IRC

Les pestanyes són a la línia de dalt: primer l'estat de la xarxa, després els canals i les converses privades en
l'ordre en què s'han obert. Una pestanya amb alguna cosa nova queda marcada; un canal on el client ja no és es mostra
entre claudàtors. La línia sota les pestanyes és el tema del canal, o, a l'estat, el servidor i el seu retard (lag).

| Tecla | Què fa |
|---|---|
| `Enter` | Diu el que s'ha escrit, o executa la `/command` |
| `Up`, `Down` | El que s'ha escrit abans en aquesta pestanya |
| `Tab` | Completa la paraula abans del cursor: un sobrenom (primer els que han parlat darrers; a l'inici de la línia seguit de `: `), un `#channel` o una `/command`. Un altre `Tab` ofereix el següent |
| `PgUp`, `PgDn` | Desplaça les línies; amb la vista desplaçada amunt, el que arriba es compta a baix a la dreta |
| `Ctrl+End` | Torna a la línia més recent |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | La pestanya següent, l'anterior |
| `Alt+1`...`Alt+9` | La pestanya d'aquest número |
| `Ctrl+W` | Tanca la pestanya: se surt d'un canal, s'oblida una conversa privada; a l'estat, es tanca la finestra |

Cada pestanya conserva el que s'hi ha deixat a mig escriure. El menú *IRC* de la finestra té *Entra...*, *Conversa
privada...*, *Sobrenom...*, *Absent*, *Llista de canals*, les pestanyes, *Parla en privat* i *Whois del sobrenom* per
al sobrenom sota el cursor de la llista, *Reconnecta*, *Desconnecta* i *Tanca*; `Enter` sobre un sobrenom de la
llista obre una conversa privada amb ell. Tancar una finestra connectada pregunta primer i després surt de la xarxa
amb el missatge de sortida.

Una línia que no comença per `/` es diu a la pestanya. Aquestes ordres són les del mateix client; qualsevol altra
s'envia al servidor tal com s'escriu (`/knock #channel` és `KNOCK #channel`), i `//text` diu el text, barra inclosa.

| Ordre | Què fa |
|---|---|
| `/join #channel [key]` | Entra a un canal (el `#` es pot ometre); diversos separats per comes |
| `/part [#channel] [reason]` | Surt del canal |
| `/msg nick text`, `/query nick [text]` | Diu alguna cosa en privat; `/query` n'obre la pestanya |
| `/me text` | Una acció: *\* me saluda* |
| `/notice target text`, `/ctcp nick command` | Una notice, una consulta CTCP (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Canvia el sobrenom |
| `/topic [text]` | Mostra o posa el tema del canal |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Expulsa, veta (un sobrenom es converteix en `nick!*@*`), les dues coses |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | Dona o treu `@` i `+` |
| `/mode [target] modes`, `/invite nick [#channel]` | Modes; una invitació |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Qui és algú; qui hi ha en un canal; els canals del servidor |
| `/away [text]`, `/back` | Absent amb un missatge, i de tornada |
| `/dcc send nick [file]`, `/dcc chat nick` | Un fitxer enviat, un xat ofert (vegeu *DCC* més avall) |
| `/clear`, `/close` | Buida la pestanya (aquí, no el seu registre); la tanca |
| `/quit [reason]` | Surt de la xarxa; la finestra es queda |
| `/raw line` | Envia una línia al servidor tal com és |

La negreta i els colors que envien els altres es mostren com els mostra mIRC (l'opció *Colors de mIRC* els
desactiva). Per enviar-ne, escriviu `%B` per a la negreta, `%C` i un número de color per al color (`%C4red`), `%I`
cursiva, `%U` subratllat, `%R` invers, `%O` per acabar-los tots, i `%%` per a un signe de percentatge: `Ctrl+B` i
`Ctrl+K` són tecles del mateix Navigator.

Una línia que anomena el sobrenom, o alguna de les *Paraules ressaltades*, és un ressaltat: es pinta com a tal, la
seva pestanya es marca, sona el timbre del terminal i, mentre el terminal no és al davant, una notificació de
l'escriptori ho avisa. Un missatge privat compta com un ressaltat.

## Xarxes

*Xarxes...* llista les xarxes desades, a `networks.toml` al directori de dades del connector
(`~/.local/share/navigator/plugin-data/irc/`). *Afegeix...* i *Edita...* obren una xarxa:

- *Servidors*: es proven per torns, separats per comes, escrits com els accepta *Connecta...*.
- *Sobrenom* i *Sobrenoms alternatius*: el sobrenom que es pren, i els que es proven quan ja està agafat (després, el
  sobrenom amb `_` afegit). Si es deixa buit, el sobrenom és el de l'opció *Sobrenom*.
- *Nom d'usuari*, *Nom real*: el que mostra `WHOIS`.
- *SASL*: iniciar la sessió als serveis de la xarxa abans d'entrar enlloc -- *PLAIN* amb el *Compte* (si no, el
  sobrenom) i la seva contrasenya, o *EXTERNAL* amb el *Certificat* de client (un fitxer PEM amb la seva clau, que
  TLS també presenta).
- Les contrasenyes de *Servidor*, *SASL* i *NickServ*: desades a l'anell de claus de l'escriptori, mai al fitxer.
  Sense anell de claus no es desa res, i les contrasenyes de SASL i NickServ es demanen en connectar a la xarxa.
- *Entra automàticament*: els canals on s'entra un cop connectat, separats per comes; `#channel key` per a un amb
  clau.
- *Ordres*: escrites un cop connectat, abans d'entrar als canals: `/mode me +x; /msg HostServ ON`, separades per `;`.
- *Identifica't a NickServ*: `IDENTIFY` enviat a NickServ un cop connectat, per a una xarxa sense SASL.
- *Connecta en iniciar*: es connecta quan s'inicia Navigator (amb l'opció *Connecta en iniciar* activada).

Una connexió que cau es torna a fer, després d'una espera que creix cada vegada, i es torna a entrar als canals on
s'era. A un servidor callat durant dos minuts se li pregunta si encara hi és; callat dos minuts més, se'n surt i es
torna a connectar. El que s'envia surt al ritme del servidor, de manera que un enganxament llarg no es pren per flood.

*Opcions > Desa l'escriptori* conserva la finestra de cada xarxa i les seves pestanyes: carregar l'escriptori torna a
connectar i torna a entrar als canals.

## Registres

Les línies de cada pestanya s'escriuen a `logs/NETWORK/TAB/YYYY-MM-DD.log` al directori de dades del connector, com a
text pla, una per línia -- `12:00:05 <ada> morning all` --, que `F3` mostra. Quan una pestanya es torna a obrir, les
seves darreres línies es llegeixen dels seus registres, damunt d'una línia *Línies del registre*. *Registre per
pestanya* desactiva els registres.

## DCC

DCC envia fitxers, i xats, directament entre dos clients, sense el servidor.

- Per un fitxer ofert es pregunta, amb el seu nom i la seva mida. Acceptat, va al *Directori de baixades* -- si no,
  al directori de baixades de l'escriptori, i si no, a `downloads` al directori de dades del connector --, amb un nom
  propi quan ja n'hi ha un amb aquest nom; quan hi ha un fitxer més curt amb aquest nom, se'n demana la resta.
- `/dcc send nick file`, o *Envia per IRC DCC...* sobre un fitxer al menú contextual d'un plafó, ofereix un fitxer;
  `/dcc send nick` sol pregunta quin, proposant primer el fitxer sota el cursor del plafó.
- `/dcc chat nick`, o un xat ofert i acceptat, obre una pestanya anomenada `=nick`, on el que s'escriu va directament
  a l'altre.
- *Transferències* llista cada transferència: rebuda (`<-`) o enviada (`->`), quant n'ha passat, a quina velocitat, o
  com ha acabat. `Del` cancel·la la que és sota el cursor.

Darrere d'un encaminador, l'altre client ha de poder arribar a aquest: poseu els *Ports DCC* (`5000-5010`) i
redirigiu-los a aquest ordinador, i l'*Adreça DCC* a l'adreça que es veu des de fora.

## Configuració

*Opcions > Configuració general > Client IRC* té el *Sobrenom* i el *Nom real* per defecte, el *Missatge de sortida*, les
*Paraules ressaltades* (separades per comes), com es mostra l'hora de cada línia (*Format de l'hora*, com `%H:%M`;
buit per a cap), quantes línies guarda cada pestanya, i els interruptors: *Colors de mIRC*, *Brunzit en ressaltar*,
*Notifica en ressaltar*, *Registre per pestanya* i *Connecta en iniciar*; i, de DCC, el *Directori de baixades*, els
*Ports DCC* i l'*Adreça DCC*.
