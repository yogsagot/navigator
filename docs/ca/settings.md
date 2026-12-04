# Configuració

*Opcions > Configuració* conté tots els paràmetres en quinze pàgines. `Ctrl+PgUp` i `Ctrl+PgDn` canvien de pàgina; les entrades d'*Opcions > Configuració* i d'*Opcions > Gestor de fitxers* obren el quadre en la seva pàgina. Si deixeu el ratolí quiet sobre una opció, se'n mostra el funcionament.

*OK* aplica els canvis a l'instant i els escriu a `navigator.ini`. *Cancel·la* els descarta.

![El quadre de configuració en la pàgina Confirmacions, amb les pestanyes de les pàgines a la part superior](shots/settings.svg)

## Sistema

![El quadre de configuració en la pàgina Sistema: les opcions, el directori temporal, què fer davant una fallada inesperada, l'avís de bloqueig i l'accés root](shots/settings-system.svg)

- *Editor intern* i *Visualitzador intern*: `F4` i `F3` usen l'editor i el visualitzador del mateix Navigator. Si es desactiven, executen el programa indicat a `$EDITOR` i `$PAGER`.
- *Usa el porta-retalls del sistema*: copia i enganxa amb el porta-retalls de l'escriptori. Si es desactiva, el Navigator en manté un de propi.
- *Mostra els fitxers ocults*: un plafó nou mostra els fitxers ocults. `Ctrl+H` ho canvia en un sol plafó.
- *Sincronitza en copiar*: cada fitxer copiat s'escriu al disc abans de comptar-se com a fet.
- *Usa el terminal intern*: `Ctrl+O` mostra la consola dins del Navigator. Si es desactiva, cedeix tot el terminal a l'intèrpret d'ordres.
- *Finestres ampliades* i *Finestres d'ordre modals*: com s'obre una ordre executada en una finestra pròpia.
- *Directori temporal*: on van els fitxers temporals. Buit vol dir `$TMPDIR`.
- *Fallades inesperades*: un error inesperat mostra un missatge amb els detalls o bé tanca el Navigator i els imprimeix.
- *Avisa d'un bloqueig als*: quants segons pot deixar de respondre el Navigator abans que el motiu s'escrigui a `errors.log`.
- *Accés root*: com es pot repetir com a root un pas al qual s'ha negat el permís: amb `sudo`, amb `pkexec` o mai.
- *Mantén root obert*: quants minuts queda obert l'accés root després de l'últim ús. Vegeu [Treballar com a root](as-root.md).

## Inici

![El quadre de configuració en la pàgina Inici: les opcions d'inici i de sortida](shots/settings-startup.svg)

- *Executa el menú d'usuari*: el menú d'usuari (`F2`) s'obre quan s'inicia el Navigator.
- *Neteja l'historial*: les entrades de l'historial que no estan fixades se suprimeixen a cada inici.
- *Surt després d'una hora inactiu*: el Navigator se'n va després d'una hora sense cap tecla ni clic.
- *Desa l'escriptori automàticament*: les finestres es desen en sortir i es tornen a posar a l'inici següent.
- *Conserva el directori*: el plafó actiu conserva el seu directori després d'una ordre i en un escriptori restaurat.

## Interfície

![El quadre de configuració en la pàgina Interfície: les opcions de la pantalla, la mida de l'historial i el retard de l'ajuda, i l'idioma, els colors, els glifs, les marques, la direcció, les pestanyes i la franja de finestres](shots/settings-interface.svg)

- *Rellotge*, *Oculta la barra de menú*, *Oculta la línia d'estat*: el rellotge de la barra de menús, la mateixa barra de menús fins a `F10`, i la barra de tecles de la línia inferior.
- *ESC per a la pantalla d'usuari*: `Esc` en una línia d'ordres buida mostra la consola fins a la tecla següent.
- *Oculta la línia d'ordres* i *Oculta la línia d'ordres automàticament*: amaguen la línia d'ordres sempre, o mentre és buida.
- *Cursor de bloc*: un cursor de bloc a la línia d'ordres.
- *Posició de l'editor* i *Posició del visor*: un fitxer es torna a obrir en la finestra i al lloc on es va deixar.
- *Registra l'historial d'edició*, *Registra l'historial de visualització*, *Registra directoris*: mantenen les llistes que mostren `Alt+PgUp`, `Alt+PgDn` i `Alt+Backspace`.
- *Mida historial*: quantes entrades conserva cada llista d'historial.
- *Retard ajuda (ms)*: quant de temps ha de reposar el ratolí abans que es mostri una ajuda; 0 per no mostrar-ne.
- *Idioma*: l'idioma dels textos i dels missatges.
- *Colors*: quants colors s'envien al terminal.
- *Glifs*: quins caràcters se suposa que té la lletra del terminal: ASCII senzill, Unicode o les icones d'una Nerd Font.
- *Enfosqueix el fons*: el que hi ha darrere d'un diàleg es pinta esvaït.
- *Marques*: com es dibuixen les caselles de selecció i els botons d'opció.
- *Direcció text*: d'esquerra a dreta, de dreta a esquerra, o com ho llegeix l'idioma.
- *Pestanyes*: on mostra les pestanyes aquest quadre.
- *Barra finestres*: si les finestres obertes es llisten a la barra de menús, per número o amb els seus títols.

## Confirmacions

Cada casella fa que el Navigator pregunti abans de l'acció: esborrar un fitxer, esborrar-ne diversos, esborrar un directori que no és buit, esborrar fitxers de només lectura, crear un directori que una còpia anomena, un arrossega-i-deixa, sortir, desar a l'editor, suprimir un marcador i tancar una finestra d'ordre la qual ordre encara s'executa.

## Estalvis de pantalla

![El quadre de configuració en la pàgina Estalvis de pantalla: els estalvis seleccionats i els disponibles, i el temps abans que en comenci un](shots/settings-savers.svg)

Un estalvi de pantalla ocupa la pantalla després d'un temps sense cap tecla ni clic.

- Els *Seleccionats* s'alternen. *Afegeix* en passa un des dels *Disponibles*, i *Treu* el retira.
- *Hora* és quant s'ha d'esperar, o *Mai*.
- *Usa el ratolí per cridar-lo*: moure el punter a la cantonada superior dreta en comença un a l'instant; mentre és a la cantonada inferior dreta no en comença cap.

## País

![El quadre de configuració en la pàgina País: el format de data, l'hora, el primer dia de la setmana, el calendari i un exemple](shots/settings-country.svg)

- *Format de data*: l'ordre en què s'escriuen les dates, o *Personalitzat* amb el format escrit a la línia *Format propi*.
- *Hora*: un rellotge de 12 hores o de 24 hores.
- *Inici setmana*: el primer dia de la setmana als calendaris.
- *Tipus de calendari* i *Vista calendari*: quin calendari mostra la finestra Calendari, i si es mostra al costat del gregorià.

*Exemple* mostra una data i una hora escrites tal com s'ha triat.

## Editor/Visualitzador

![El quadre de configuració en la pàgina Editor/Visualitzador: les opcions de l'editor, les del visualitzador, els marges, la mida de la tabulació, el divisor de línia i la codificació de reserva](shots/settings-editor-viewer.svg)

Amb què comença una finestra nova d'editor o de visualitzador. La major part de les de l'editor es poden canviar en una sola finestra des del seu menú *Opcions*.

Opcions de l'editor:

- *Crea còpies de seguretat*: en desar amb `F2` es conserva el fitxer antic com a `NOM.bak`.
- *Retrocés treu el sagnat*: `Backspace` dins dels espais del principi torna al sagnat d'una línia anterior.
- *Parèntesis automàtics*: en teclejar `(`, `{` o `[` s'escriu també la seva parella.
- *Sagnat automàtic*: `Enter` sagna la línia nova com l'anterior.
- *Ajustament automàtic* i *Justifica en ajustar*: una línia escrita més enllà del marge dret s'ajusta, i la línia que es deixa enrere s'eixampla fins al marge.
- *Blocs verticals*: els blocs es marquen com a columnes.
- *Emplenament òptim*: els espais que arriben a una tabulació s'escriuen com una tabulació.
- *Realça la línia* i *Realça la columna*: es ressalten la línia i la columna del cursor.
- *Blocs persistents*: el bloc continua marcat quan es mou el cursor. *Sobreescriu els blocs*, amb l'anterior desactivada: teclejar i enganxar substitueixen el bloc.
- *Bloca el fitxer*: l'editor reté un bloqueig sobre el seu fitxer que altres programes poden veure.
- *Tab insereix tabulacions*: `Tab` insereix un caràcter de tabulació, no espais.
- *Números de línia*: les línies es numeren a l'esquerra.
- *Servidor de llenguatge*: un editor nou obre el seu text al [servidor de llenguatge](editor.md#servidors-de-llenguatge) que `lsp.ini` hi assigna. Desactivat per defecte, perquè inicia un programa.
- *Franja d'opcions*: el marc inferior mostra les opcions de la finestra, i un clic en canvia una.

Opcions del visualitzador: *Mode hex* obre els fitxers en hexadecimal, *Ajusta les línies* ajusta les línies llargues, i *Franja d'opcions* és com la de l'editor.

- *Marge esquerre*, *Marge dret*, *Paràgraf*: els marges per al [format de paràgrafs](editor.md#marges).
- *Mida de la tabulació*: l'amplada d'una tabulació.
- *Divisor línia (editor)*: el final de línia que rep un fitxer nou.
- *Codificació de reserva*: com llegeix l'editor un fitxer que no és UTF-8.

## Tipus de visualització

![El quadre de configuració en la pàgina Tipus de visualització: cada classe de fitxer que F3 mostra de manera especial, amb una casella per activar-la i les seves màscares de fitxers](shots/settings-viewer-types.svg)

Quins fitxers mostra `F3` com una altra cosa que el seu text: Markdown, reStructuredText i HTML com a pàgina, PDF com el seu text, les imatges com a imatges, CSV i TSV com a taula, i els fitxers estructurats (JSON, YAML, TOML, XML) com a arbre. Cadascun té una casella per activar-lo i una línia de [màscares de fitxers](panels.md#màscares-de-fitxers) que diu a quins fitxers s'aplica. *Bases de dades SQLite* és la màscara dels fitxers que s'han d'obrir com a base de dades.

## Plafons de fitxers

![El quadre de configuració en la pàgina Plafons de fitxers: el comportament i les opcions de visualització dels plafons, el botó dret i el recordatori de la configuració dels directoris](shots/settings-file-manager.svg)

Comportament:

- *Canvi automàtic de directori*: el plafó segueix el cursor a l'arbre del costat.
- *Arrossegar-i-deixar columnes*: es poden arrossegar fitxers fora d'un plafó amb el ratolí.
- *Xiulet després de copiar*: la campana del terminal sona quan acaba una còpia.
- *RETORN obre arxius*: `Enter` sobre un arxiu hi entra com en un directori.
- *RETORN munta imatges de disc*: `Enter` sobre un fitxer `.iso` o `.img` el munta i l'obre.
- *ESPAI canvia la selecció*, *SUPR esborra fitxers*, *Retrocés - directori superior*: aquestes tecles actuen sobre el plafó mentre la línia d'ordres és buida.
- *Usa les tecles ←/→*: les fletxes, `Home` i `End` editen una línia d'ordres que té text. Desactivat, ho fan amb `Shift`.
- *Actualitza plafons automàt.*: un plafó torna a llegir el seu directori quan canvia al disc.
- *F8 mou a la Paperera*: `F8` mou els fitxers a la Paperera en lloc d'esborrar-los.
- *Altres fitxers a l'escriptori*: `Enter` sobre un fitxer sense cap programa assignat l'obre amb l'aplicació de l'escriptori.
- *Torna a l'última posició*: en tornar a un directori, el cursor queda on es va deixar.
- *Amplada col. Miller*: l'amplada d'una columna a la vista Miller.

Visualització:

- *Títols de columna*: una fila de capçalera sobre les columnes.
- *Divisor d'informació*: una línia sobre els totals sota la llista.
- *Caràcter de marca* i *Signe marca*: un fitxer marcat s'assenyala amb un signe, i quin signe.
- *Línia de destinació de l'enllaç*: una línia sota el plafó mostra on apunta un enllaç simbòlic.
- *Indicadors d'opció*: el marc inferior mostra les opcions del plafó, i un clic en canvia una.
- *Estat de Git*: en un arbre de treball de git, l'estat de cada fitxer, i la branca al títol.

*Botó dret* tria què fa el botó dret del ratolí en un plafó: obrir el menú contextual o marcar fitxers. *Recorda la config. del directori* tria quins directoris conserven el seu propi ordre, vista, columnes i màscara de fitxers.

## Plafó d'informació

![El quadre de configuració en la pàgina Plafó d'informació: les línies que mostra el plafó d'informació, totes marcades](shots/settings-drive-info.svg)

Quines línies mostra el plafó d'informació (`Ctrl+L`): el nom del directori, els seus totals, el fitxer sota el cursor, els detalls del suport, la mida del volum, l'espai lliure i l'etiqueta, la memòria de la màquina i el fitxer d'informació del directori.

## Valors dels plafons

![El quadre de configuració en la pàgina Valors dels plafons: l'ordre, les línies sota la llista, el plafó esquerre i el mode del plafó](shots/settings-panel-defaults.svg)

Com comencen els plafons d'un gestor de fitxers nou.

- *Ordena per* i *Ordre invers*: l'ordre en què es llisten els fitxers.
- *Mida del directori*: es compta i es mostra la mida de cada directori.
- *Fitxer actual*, *Fitxers seleccionats*, *Totals*, *Espai lliure*: les línies sota la llista.
- *Ressaltat de fitxers*: els fitxers es pinten segons el seu tipus.
- *Executables primer* i *Arxius primer*: aquests fitxers es llisten abans dels altres.
- *El plafó esquerre del gestor nou serà...*: un plafó de fitxers, el plafó d'informació, un arbre o res.
- *Mode plafó*: la vista simple, detallada o de llista.

## Columnes

![El quadre de configuració en la pàgina Columnes: les columnes per al disc, per a una cerca de fitxers i per a un arxiu](shots/settings-column-defaults.svg)

Quines columnes mostra un plafó en la seva vista detallada, per separat per a tres classes de llista. `Alt+K` les canvia per a un sol plafó; vegeu [Configuració de columnes](panels.md#configuració-de-columnes).

- *Disc*: un directori al disc o en un servidor. Les columnes són *Mida*, *Atributs*, *Enllaços* (quants noms té el fitxer), *Propietari* i *Data*.
- *Cerca*: la llista amb què la [cerca de fitxers](panels.md#cerca-de-fitxers) omple un plafó. Les mateixes columnes.
- *Arxius*: dins d'un arxiu. *Mida original*, *Mida comprimida*, *Taxa* (quant s'ha comprimit), *Atributs*, *Propietari* i *Data*.

## Ressaltat

![El quadre de configuració en la pàgina Ressaltat: les màscares de fitxers dels cinc grups que els plafons pinten](shots/settings-highlight-groups.svg)

Les [màscares de fitxers](panels.md#màscares-de-fitxers) dels cinc grups que els plafons pinten: *Imatges*, *Àudio i vídeo*, *Documents*, *Codi font* i *Temporals*. Un fitxer que coincideix amb la màscara d'un grup es llista amb el color d'aquest grup mentre *Ressaltat de fitxers* és marcat per al plafó. Els colors mateixos són els del tema, i es canvien a *Opcions > Colors* ([Colors](customizing.md#colors)).

Aquests grups pinten els noms als plafons; quins colors rep el text dins d'un fitxer al visualitzador i a l'editor es defineix a `highlight.ini` ([Ressaltat de sintaxi](editor.md#ressaltat-de-sintaxi)).

## Comunicacions

![El quadre de configuració en la pàgina Comunicacions: els temps de les connexions, els fitxers portats, la integració amb l'escriptori, les opcions d'ssh i les notificacions](shots/settings-remote.svg)

- *Keep-alive cada*: cada quant s'envia un missatge per mantenir oberta una connexió amb un servidor.
- *La connexió espera*: quant s'espera que un servidor respongui.
- *Tanca inactiva després de*: quant de temps queda oberta una connexió sense usar.
- *Cerca canvis cada*: cada quant es comprova si ha canviat un directori d'un servidor.
- *Un fitxer portat que un programa ha canviat torna*: si aquest fitxer es torna a pujar: després de preguntar, sempre o mai.
- *Integració amb l'escriptori*: els serveis de quin escriptori s'usen per a volums, enllaços i obrir fitxers.
- *Opcions d'ssh de l'intèrpret remot*: paraules afegides a l'ordre `ssh` de cada intèrpret remot.
- *Notifica quan acabi una operació llarga*: com se li diu a l'escriptori que una operació llarga ha acabat mentre el terminal era en segon pla.

## Eines

![El quadre de configuració en la pàgina Eines: els fitxers d'identitat d'age, i cada quant llegeixen la llista de processos, els serveis i el monitor del sistema](shots/settings-tools.svg)

- *Fitxers d'identitat d'age*: els fitxers de claus amb què desxifra `age`.
- *Llista de processos cada*, *Serveis llegeix cada*, *Monitor sistema cada*: cada quant s'actualitzen aquestes finestres.
- *Gestor de serveis*: amb quin gestor de serveis parla la finestra Serveis.
- *Línies del journal a F3*: quant del registre d'un servei obre `F3`.
