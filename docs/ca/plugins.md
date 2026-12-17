# Connectors

Un connector és codi escrit per algú que no són els autors del Navigator, que el Navigator carrega quan s'inicia.
Un connector pot afegir ordres, elements de menú, finestres, paràmetres, columnes del plafó, connexions i formats
d'arxiu, o refusar una operació (un connector pot impedir que s'esborrin certs fitxers, per exemple). Els connectors
no formen part del DOS Navigator, que no en tenia cap.

**Un connector s'executa amb els vostres drets**: pot llegir i canviar tot el que podeu llegir i canviar vós.
Instal·leu connectors del catàleg, els connectors del qual algú ha llegit, o de persones de qui us fieu.

Qualsevol canvi en els connectors té efecte la propera vegada que s'inicia el Navigator. El Navigator mai no carrega
ni descarrega un connector mentre s'executa.

## On afegeixen els connectors als menús

Els connectors no allarguen els menús del Navigator. Un joc és a `≡ > Jocs`, que ocupa el lloc de *Joc* un cop
instal·lat un connector de joc, amb el joc propi del Navigator en primer lloc. El que un connector afegeix a un altre
menú és al submenú *Connectors* d'aquell menú (`Utilitats > Connectors`, `Disc > Connectors`), igual que el que
afegeix a un menú del clic dret és al submenú *Connectors* d'aquell menú. Cadascun apareix només quan algun
connector hi ha posat alguna cosa.

Una funció que formava part del Navigator abans de convertir-se en un dels [connectors propis del
Navigator](#els-connectors-propis-del-navigator) conserva el seu lloc antic: *Fitxer > Projectes*, *Fitxer >
Codificació > Xifratge*, *Editor > Opcions > Visualització dividida*, *Editor > Servidor de llenguatge*, *Disc > Mida dels directoris*, i les entrades d'*Utilitats > Enllaç* i d'*Utilitats >
Intèrpret remot*.

## Els connectors propis del Navigator

Els autors del Navigator també escriuen aquests connectors, però no formen part dels paquets del Navigator:
instal·leu-ne un des del [catàleg](#el-catàleg) o amb `nav plugin install ID`. Un cop instal·lat, el seu manual
apareix a *Connectors*, al final del sumari de l'Ajuda.

| Connector | Què afegeix |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Servidors FTP i FTPS, recursos compartits de Windows i Samba, Amazon S3 i emmagatzematge compatible, i tots els remots que té rclone |
| `containers`, `k8s` | Contenidors de Docker i Podman, dispositius Android per adb, pods de Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument i altres, mostrats com a pàgina amb `F3` |
| `encryption` | *Fitxer > Codificació > Xifratge*, amb GnuPG o age |
| `dirsizes` | *Disc > Mida dels directoris*: què ocupa l'espai dins d'un directori |
| `preview` | *Editor > Opcions > Visualització dividida*: Mostra un text Markdown o HTML processat al seu costat |
| `lsp` | *Editor > Servidor de llenguatge*: Obre el text al servidor de llenguatge que lsp.ini hi indica |
| `api` | *Utilitats > Connectors > Client de l'API*: peticions HTTP enviades i desades com ho fa Bruno, amb entorns i historial; importació de Postman, OpenAPI i cURL |
| `irc` | *Utilitats > Connectors > Client IRC*: IRC a la manera de mIRC, una pestanya per a cada canal i conversa privada, amb registres i transferències de fitxers per DCC |
| `projects` | *Fitxer > Projectes*: l'arbre d'una carpeta al costat de l'editor, els seus fitxers en pestanyes |
| `processes`, `services` | La llista de processos i el monitor del sistema; els serveis del sistema |
| `git`, `vcs` | El registre, les comissions i les branques de git; lletres d'estat per a git, Mercurial, Subversion i Jujutsu |

El catàleg recull la resta: còpies de seguretat, instantànies, caixes fortes, etiquetes, fotos, música, eines de
PDF, un reproductor de música, tasques de cron, una compartició web, un assistent i jocs.

## El quadre Connectors

`Opcions > Connectors` llista tots els connectors, amb la seva versió i el seu estat:

| Estat | Què vol dir |
|---|---|
| En execució | Carregat i funcionant |
| Desactivat | Desactivat; el Navigator no el carrega |
| Ha fallat | Ha generat un error en carregar-se o iniciar-se, i s'ha deixat fora. Les línies sota la llista diuen per què, primer; [`Per què`](#quan-un-connector-falla) mostra l'informe sencer |
| D'un altre Navigator | S'ha escrit per a una altra versió del Navigator, o de la seva interfície de connectors, i no es carrega |
| Activat en reiniciar, Desactivat en reiniciar, Suprimit en reiniciar, *versió* en reiniciar | Un canvi que espera que el Navigator s'iniciï de nou |

Les línies sota la llista tracten del connector sota el cursor: per què ha fallat o s'ha deixat fora, si és el cas,
després la seva descripció, la categoria i les etiquetes, i després d'on ve: instal·lat pel Navigator, instal·lat
amb pip, o un directori a `plugins/` al costat de `navigator.ini`.

| Botó | Què fa |
|---|---|
| Activa, Desactiva | Activa o desactiva el connector a partir del proper inici. S'escriu a `navigator.ini`, sota `[plugins]` |
| Suprimeix | Suprimeix un connector que ha instal·lat el Navigator, i pregunta si també cal suprimir-ne els paràmetres, les taules a la base de dades i els fitxers. Un connector instal·lat amb pip se suprimeix amb pip; un de `plugins/`, esborrant-ne el directori |
| Instal·la | Instal·la un connector des d'un fitxer o una adreça (vegeu més avall) |
| Catàleg | Obre el [catàleg](#el-catàleg) |
| Paràmetres | Obre la pàgina del connector a `Opcions > Configuració general`, per a un connector en execució que en tingui |
| Per què | Per a un connector que ha fallat o s'ha deixat fora: [per què](#quan-un-connector-falla), sencer |
| Reinicia | Torna a iniciar el Navigator, conservant les finestres de l'escriptori, perquè els canvis tinguin efecte. Pregunta pels textos no desats i la feina en segon pla com en sortir |
| Tanca | Tanca el quadre. El que han fet els botons es conserva |

## Quan un connector falla

`Per què` obre un quadre amb el motiu pel qual ha fallat el connector i, a sota, l'informe que el Navigator ha
escrit a `errors.log` (al costat de la seva base de dades) quan el connector ha generat un error mentre s'importava,
es registrava o s'iniciava: l'error i les línies de codi d'on ve, l'última línia l'error mateix. `Copia` posa el
motiu i l'informe al porta-retalls, per enviar-los a qui mantingui el connector. Un connector deixat fora abans
que se n'executés cap codi (no s'ha pogut llegir el seu `plugin.toml`, o és per a un altre Navigator) no té
informe: el motiu és tot el que hi ha.

Motius habituals:

| Motiu | Què cal fer |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | El connector necessita una biblioteca que no està instal·lada. Reinstal·leu-lo des del catàleg, que instal·la el que necessita, o instal·leu la biblioteca |
| `... is not an installed package` | Un punt d'entrada anomena un paquet que Python no troba: un connector suprimit amb pip però no del tot. Reinstal·leu-lo o suprimiu-lo amb pip |
| `... has the id` | Dos connectors tenen el mateix id; es carrega el primer que es troba i l'altre es deixa fora |

## El catàleg

`Catàleg` llegeix l'índex de connectors, la llista dels connectors que han llegit els mantenidors del Navigator, i
els mostra en una graella tan gran com permet la pantalla. Escriviu a `Cerca` (o simplement escriviu a la graella)
per quedar-vos amb els connectors que tenen cada paraula escrita al nom, la descripció o les etiquetes. `Categoria`
es queda amb els d'un tipus: fitxers i unitats, visors i documents, desenvolupament, sistema, multimèdia,
productivitat, IA, jocs, o tots. Cada fila mostra:

| Columna | Què mostra |
|---|---|
| Estat | *Instal·lat*, *Actualització* (ha sortit una versió més nova que la vostra), *No disponible* (cap versió no és adequada per a aquest Navigator, Python o ordinador), o res: no instal·lat |
| Connector, Nom | L'id del connector i el seu nom |
| Categoria | De quin tipus és el connector (en una pantalla prou ampla; si no, es mostra sota la graella) |
| Darrera | La seva versió més nova adequada per a aquest Navigator, Python i ordinador |
| Instal·lat | La versió que teniu, si en teniu |
| Descripció | Què fa (en una pantalla prou ampla; si no, es mostra sota la graella) |

Els connectors instal·lats es dibuixen amb el color de ressaltat de la llista, les actualitzacions en negreta, i els
no disponibles atenuats. Feu clic al títol d'una columna per ordenar-hi, i de nou per invertir l'ordre. La línia
sobre la graella compta els connectors llistats, quants n'hi ha d'instal·lats i quants tenen una actualització.
Sota la graella hi ha la descripció del connector del cursor, la seva categoria i etiquetes, i què n'hi ha
d'instal·lat.

El botó del costat diu què farà: `Instal·la` instal·la la versió adequada més nova, `Actualitza` substitueix la
vostra versió per aquesta, i hi diu `Instal·lat` (i no fa res) quan teniu la darrera. Fer doble clic en una fila, o
`Enter` a sobre, fa el mateix. El catàleg es queda obert, i la seva fila passa a *Instal·lat*, de manera que podeu
continuar amb el connector següent. `Actualitza-ho tot`, a dalt, actualitza tots els connectors que tenen una
actualització, l'un rere l'altre sota una barra de progrés; `Cancel·la` s'atura quan s'acaba el connector que
s'està instal·lant, i un connector que falla s'indica al final mentre la resta s'actualitza igualment. El que s'ha
instal·lat s'executa a partir del proper inici del Navigator: tancar el catàleg torna al quadre Connectors, on ho fa
`Reinicia`.

Cada connector i cada biblioteca que necessita es baixen i es comproven amb la suma de verificació que dona
l'índex; un fitxer que no coincideix es refusa. L'índex està signat, i el Navigator en comprova la signatura quan
`gpg` està instal·lat. Quan la línia del peu del catàleg diu que l'índex no està verificat, el Navigator no l'ha
pogut comprovar, i es refia de la connexió segura i de les sumes de verificació.

## Instal·lar des d'un fitxer

`Instal·la` demana el wheel d'un connector (un fitxer `.whl`), un `.zip` del seu paquet, o una adreça `https://`
de qualsevol dels dos. Ningú no ha revisat un connector instal·lat d'aquesta manera, així que el Navigator pregunta
abans d'instal·lar-lo.

## Des de la línia d'ordres

L'ordre `nav plugin` fa el mateix sense obrir el Navigator:

```
nav plugin list                    tots els connectors i el seu estat
nav plugin search WORDS            els connectors del catàleg amb aquestes paraules (--category ID: d'un tipus)
nav plugin install NAME            un connector del catàleg (NAME==VERSION per a una versió concreta)
nav plugin install FILE.whl        un connector des d'un fitxer o una adreça https://, després de preguntar
nav plugin update                  versions més noves del que ha instal·lat el catàleg
nav plugin disable NAME            i enable
nav plugin remove NAME             --purge també en suprimeix els paràmetres, les taules i els fitxers
nav plugin info NAME               què diu el connector de si mateix, i on és
```

`nav --no-plugins` inicia el Navigator sense cap connector, cosa que ajuda quan un connector impedeix que el
Navigator funcioni.

## On es guarden els connectors

El Navigator guarda els connectors que instal·la a `~/.local/share/navigator/plugins/` (sota `$XDG_DATA_HOME` quan
està definida), i els fitxers propis d'un connector a `~/.local/share/navigator/plugin-data/`. El Navigator no
carrega cap connector d'un directori que pugui canviar un altre usuari. Les pàgines d'ajuda d'un connector apareixen
a la pàgina de sumari d'aquesta ajuda, a *Connectors*.
