# Complementos

Un complemento é código escrito por alguén que non son os autores de Navigator, que Navigator carga ao iniciarse.
Un complemento pode engadir ordes, elementos de menú, xanelas, axustes, columnas do panel, conexións e formatos de
arquivo, ou rexeitar unha operación (un complemento pode impedir que se borren certos ficheiros, por exemplo). Os
complementos non forman parte de DOS Navigator, que non tiña ningún.

**Un complemento execútase cos seus dereitos**: pode ler e cambiar todo o que poida vostede. Instale complementos do
catálogo, cuxos complementos alguén leu, ou de persoas nas que confíe.

Calquera cambio nos complementos ten efecto a próxima vez que se inicie Navigator. Navigator nunca carga nin
descarga un complemento mentres se executa.

## Onde engaden os complementos aos menús

Os complementos non alongan os menús de Navigator. Un xogo está en `≡ > Xogos`, que ocupa o lugar de *Xogo* unha vez
instalado un complemento de xogo, co xogo propio de Navigator en primeiro lugar. O que un complemento engade a outro
menú está no submenú *Complementos* dese menú (`Utilidades > Complementos`, `Disco > Complementos`), igual que o que
engade a un menú do clic dereito está no submenú *Complementos* dese menú. Cada un aparece só cando algún
complemento puxo algo nel.

Unha función que formaba parte de Navigator antes de converterse nun dos [complementos propios de
Navigator](#os-complementos-propios-de-navigator) conserva o seu lugar de antes: *Ficheiro > Proxectos*, *Ficheiro >
Codificación > Cifrado*, *Editor > Opcións > Vista previa dividida*, *Editor > Servidor de linguaxe*, *Disco > Tamaño dos directorios*, e as entradas de *Utilidades > Ligazón* e de
*Utilidades > Shell remoto*.

## Os complementos propios de Navigator

Os autores de Navigator tamén escriben estes complementos, pero non forman parte dos paquetes de Navigator: instale
un desde o [catálogo](#o-catálogo) ou con `nav plugin install ID`. Unha vez instalado, o seu manual aparece en
*Complementos*, ao final do índice da Axuda.

| Complemento | Que engade |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Servidores FTP e FTPS, recursos compartidos de Windows e Samba, Amazon S3 e almacenamento compatible, e todos os remotos que ten rclone |
| `containers`, `k8s` | Contedores de Docker e Podman, dispositivos Android por adb, pods de Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument e outros, mostrados como páxina con `F3` |
| `encryption` | *Ficheiro > Codificación > Cifrado*, con GnuPG ou age |
| `dirsizes` | *Disco > Tamaño dos directorios*: que ocupa o espazo dentro dun directorio |
| `preview` | *Editor > Opcións > Vista previa dividida*: Mostrar un texto Markdown ou HTML procesado ao seu carón |
| `lsp` | *Editor > Servidor de linguaxe*: Abrir o texto no servidor de linguaxe que lsp.ini indica para el |
| `api` | *Utilidades > Complementos > Cliente API*: peticións HTTP enviadas e gardadas como as garda Bruno, con contornos e historial; importación de Postman, OpenAPI e cURL |
| `irc` | *Utilidades > Complementos > Cliente IRC*: IRC ao xeito de mIRC, unha lapela para cada canle e conversa privada, con rexistros e transferencias de ficheiros por DCC |
| `projects` | *Ficheiro > Proxectos*: a árbore dun cartafol ao lado do editor, os seus ficheiros en lapelas |
| `processes`, `services` | A lista de procesos e o monitor do sistema; os servizos do sistema |
| `git`, `vcs` | O rexistro, as remisións e as ramas de git; letras de estado para git, Mercurial, Subversion e Jujutsu |

O catálogo recolle o resto: copias de seguridade, instantáneas, caixas fortes, etiquetas, fotos, música, ferramentas
de PDF, un reprodutor de música, tarefas de cron, unha compartición web, un asistente e xogos.

## A caixa Complementos

`Opcións > Complementos` lista todos os complementos, coa súa versión e o seu estado:

| Estado | Que significa |
|---|---|
| En execución | Cargado e funcionando |
| Desactivado | Desactivado; Navigator non o carga |
| Fallou | Produciu un erro ao cargarse ou iniciarse, e deixouse fóra. As liñas baixo a lista din por que, primeiro; [`Por que`](#cando-un-complemento-falla) mostra o informe enteiro |
| Para outro Navigator | Escribiuse para outra versión de Navigator, ou da súa interface de complementos, e non se carga |
| Activo ao reiniciar, Inactivo ao reiniciar, Eliminado ao reiniciar, *versión* ao reiniciar | Un cambio que agarda a que Navigator se inicie de novo |

As liñas baixo a lista tratan do complemento baixo o cursor: por que fallou ou se deixou fóra, se foi o caso, despois
a súa descrición, a categoría e as etiquetas, e despois de onde vén: instalado por Navigator, instalado con pip, ou un
directorio en `plugins/` ao lado de `navigator.ini`.

| Botón | Que fai |
|---|---|
| Activar, Desactivar | Activa ou desactiva o complemento a partir do próximo inicio. Escríbese en `navigator.ini`, baixo `[plugins]` |
| Eliminar | Elimina un complemento que instalou Navigator, e pregunta se tamén hai que eliminar os seus axustes, as súas táboas na base de datos e os seus ficheiros. Un complemento instalado con pip elimínase con pip; un de `plugins/`, borrando o seu directorio |
| Instalar | Instala un complemento desde un ficheiro ou un enderezo (vexa máis abaixo) |
| Catálogo | Abre o [catálogo](#o-catálogo) |
| Opcións | Abre a páxina do complemento en `Opcións > Configuración xeral`, para un complemento en execución que a teña |
| Por que | Para un complemento que fallou ou se deixou fóra: [por que](#cando-un-complemento-falla), enteiro |
| Reiniciar | Inicia Navigator de novo, conservando as xanelas do escritorio, para que os cambios teñan efecto. Pregunta polos textos sen gardar e o traballo en segundo plano como ao saír |
| Pechar | Pecha a caixa. O que fixeron os botóns consérvase |

## Cando un complemento falla

`Por que` abre unha caixa co motivo polo que fallou o complemento e, debaixo, o informe que Navigator escribiu en
`errors.log` (ao lado da súa base de datos) cando o complemento produciu un erro mentres se importaba, se rexistraba
ou se iniciaba: o erro e as liñas de código de onde vén, a última liña o propio erro. `Copiar` pon o motivo e o
informe no portapapeis, para envialos a quen manteña o complemento. Un complemento deixado fóra antes de que se
executase ningún código seu (non se puido ler o seu `plugin.toml`, ou é para outro Navigator) non ten informe: o
motivo é todo o que hai.

Motivos habituais:

| Motivo | Que facer |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | O complemento necesita unha biblioteca que non está instalada. Reinstáleo desde o catálogo, que instala o que necesita, ou instale a biblioteca |
| `... is not an installed package` | Un punto de entrada nomea un paquete que Python non atopa: un complemento eliminado con pip pero non de todo. Reinstáleo ou elimíneo con pip |
| `... has the id` | Dous complementos teñen o mesmo id; cárgase o primeiro que se atopa e o outro déixase fóra |

## O catálogo

`Catálogo` le o índice de complementos, a lista dos complementos que leron os mantedores de Navigator, e móstraos
nunha grella tan grande como permita a pantalla. Escriba en `Buscar` (ou simplemente escriba na grella) para quedar
cos complementos que teñen cada palabra escrita no nome, na descrición ou nas etiquetas. `Categoría` queda cos dun
tipo: ficheiros e unidades, visores e documentos, desenvolvemento, sistema, multimedia, produtividade, IA, xogos, ou
todos. Cada fila mostra:

| Columna | Que mostra |
|---|---|
| Estado | *Instalado*, *Actualización* (saíu unha versión máis nova ca a súa), *Non dispoñible* (ningunha versión é axeitada para este Navigator, Python ou ordenador), ou nada: non instalado |
| Complemento, Nome | O id do complemento e o seu nome |
| Categoría | De que tipo é o complemento (nunha pantalla abondo ancha; se non, móstrase baixo a grella) |
| Última | A súa versión máis nova axeitada para este Navigator, Python e ordenador |
| Instalado | A versión que ten, se ten algunha |
| Descrición | Que fai (nunha pantalla abondo ancha; se non, móstrase baixo a grella) |

Os complementos instalados debúxanse coa cor de resaltado da lista, as actualizacións en negra, e os non dispoñibles
atenuados. Prema no título dunha columna para ordenar por ela, e de novo para inverter a orde. A liña sobre a grella
conta os complementos listados, cantos están instalados e cantos teñen unha actualización. Baixo a grella está a
descrición do complemento do cursor, a súa categoría e etiquetas, e o que hai instalado del.

O botón do lado di o que fará: `Instalar` instala a versión axeitada máis nova, `Actualizar` substitúe a súa versión
por ela, e pon `Instalado` (e non fai nada) cando ten a última. Facer dobre clic nunha fila, ou `Enter` sobre ela,
fai o mesmo. O catálogo queda aberto, e a súa fila pasa a *Instalado*, de modo que pode continuar co complemento
seguinte. `Actualizar todos`, arriba, actualiza todos os complementos que teñen unha actualización, un tras outro
baixo unha barra de progreso; `Cancelar` detense cando remata o complemento que se está a instalar, e un complemento
que falla indícase ao final mentres o resto se actualiza igualmente. O instalado execútase a partir do próximo
inicio de Navigator: pechar o catálogo volve á caixa Complementos, onde o fai `Reiniciar`.

Cada complemento e cada biblioteca que necesita descárganse e compróbanse coa suma de verificación que dá o índice;
un ficheiro que non coincide rexéitase. O índice está asinado, e Navigator comproba a sinatura cando `gpg` está
instalado. Cando a liña do pé do catálogo di que o índice non está verificado, Navigator non o puido comprobar, e
confía na conexión segura e nas sumas de verificación.

## Instalar desde un ficheiro

`Instalar` pide o wheel dun complemento (un ficheiro `.whl`), un `.zip` do seu paquete, ou un enderezo `https://`
de calquera dos dous. Ninguén revisou un complemento instalado deste xeito, así que Navigator pregunta antes de
instalalo.

## Desde a liña de ordes

A orde `nav plugin` fai o mesmo sen abrir Navigator:

```
nav plugin list                    todos os complementos e o seu estado
nav plugin search WORDS            os complementos do catálogo con esas palabras (--category ID: dun tipo)
nav plugin install NAME            un complemento do catálogo (NAME==VERSION para unha versión concreta)
nav plugin install FILE.whl        un complemento desde un ficheiro ou un enderezo https://, despois de preguntar
nav plugin update                  versións máis novas do que instalou o catálogo
nav plugin disable NAME            e enable
nav plugin remove NAME             --purge tamén elimina os seus axustes, táboas e ficheiros
nav plugin info NAME               o que di o complemento de si mesmo, e onde está
```

`nav --no-plugins` inicia Navigator sen ningún complemento, o que axuda cando un complemento impide que Navigator
funcione.

## Onde se gardan os complementos

Navigator garda os complementos que instala en `~/.local/share/navigator/plugins/` (baixo `$XDG_DATA_HOME` cando
está definida), e os ficheiros propios dun complemento en `~/.local/share/navigator/plugin-data/`. Navigator non
carga ningún complemento dun directorio que poida cambiar outro usuario. As páxinas de axuda dun complemento
aparecen na páxina de índice desta axuda, en *Complementos*.
