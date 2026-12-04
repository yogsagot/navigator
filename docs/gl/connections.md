# Conexións

Como se pon un panel nun servidor, e como se gardan as conexións que usa. Que é cada tipo de lugar, e as outras
maneiras de chegar a un, están en [Lugares distintos do disco](drives.md).

## O xestor de ligazóns

Cada entrada de *Utilidades > Ligazón*, como *SSH (SFTP)* (`Alt+F11`), abre á esquerda as conexións gardadas para
ese protocolo e á dereita as liñas dunha conexión.

![A caixa de ligazón SSH: tres conexións gardadas á esquerda, o nome, o servidor, o usuario, o porto e o directorio da primeira á dereita](shots/link-manager.svg)

- A caixa ábrese coas liñas baleiras. Énchaas e prema *Conectar* para unha conexión que non se garda.
- Escolla unha conexión baixo *Gardadas* para poñela nas liñas. Un dobre clic conecta con ela.
- *Nova* crea unha conexión gardada, baixo un nome sobre o que pode escribir. *Gardar* garda o que cambiou; unha
  conexión cambiada márcase con `*`, e ao saír dela pregúntase se se garda. *Eliminar* elimina a conexión.
- *Conectar* manda o panel activo alí. Desde *Utilidades > Shell remoto* abre en cambio un shell nunha xanela.

As liñas son as de [unha conexión](#unha-conexión). Cada unha lembra o que tiña antes; `Down` nunha liña abre o seu
historial.

O xestor de SSH ten tres máis:

- *Opcións de ssh* pásanse a `ssh` cando se abre un shell remoto.
- *Reenvíos* establece os [reenvíos de portos](#reenvíos-de-portos) da conexión.
- *Copiar clave* pon unha das súas claves públicas no servidor, para que as conexións posteriores non necesiten
  contrasinal.

*Configurar* no xestor de rclone executa `rclone config` para configurar os remotos.

## Unha conexión

![A caixa de ligazón SSH cuberta: servidor, usuario, porto, directorio e nome, e Gardar na lista de ligazóns](shots/connect.svg)

| Liña | Que é |
|---|---|
| *Servidor* | O nome ou o enderezo do servidor. Para SSH vale un nome `Host` de `~/.ssh/config`, e o que di o ficheiro completa o usuario e o porto que se deixen baleiros |
| *Usuario* | O usuario co que conectar |
| *Porto* | O porto, cando non é o habitual do protocolo |
| *Directorio* | Onde comeza o panel no servidor |
| *Nome* | O nome co que se garda a conexión |

As liñas difiren un pouco entre protocolos: unha conexión FTP ten *Cifrar con TLS*, que a converte en FTPS, e un
lugar GVfs/KIO ten só un *Nome* e unha *URI*.

*Gardar na lista de ligazóns* garda a conexión co seu nome, para volver conectar nun só paso.

## Contrasinais e frases de paso

O contrasinal dun servidor, ou a frase de paso dunha clave privada, pídese cando a conexión o necesita. *Gardar no
anel de claves* lémbrao no anel de claves do escritorio, así que non se volve pedir. Só se mostra onde hai un anel
de claves onde gardalo.

## Unha clave de servidor descoñecida

A primeira vez que se conecta a un servidor SSH, a súa clave non está en `~/.ssh/known_hosts`, e pregúntase se
continuar, como fai `ssh`.

![A pregunta Servidor SSH descoñecido: o servidor, o tipo e a pegada dixital da clave, e os botóns Aceptar, Gardar e Cancelar](shots/host-key.svg)

- *Aceptar* confía na clave só para esta conexión.
- *Gardar* tamén a escribe en `~/.ssh/known_hosts`, así que non se volve preguntar.
- *Cancelar* non conecta.

Compare a pegada dixital que se mostra con unha que obtivese do administrador do servidor antes de aceptar.

## Reenvíos de portos

*Reenvíos* no xestor de SSH lista os reenvíos de portos dunha conexión. *Engadir*, *Editar* e *Eliminar* cambian a
lista, que se garda coa conexión cando se garda esta.

![A caixa Reenvíos de portos: dous reenvíos locais, un remoto e un dinámico SOCKS, con Engadir, Editar e Eliminar](shots/port-forwards.svg)

| Tipo | Que fai |
|---|---|
| *Local (-L)* | Un porto desta máquina leva ao destino, alcanzado desde o servidor |
| *Remoto (-R)* | Un porto do servidor leva ao destino, alcanzado desde esta máquina |
| *Dinámico, SOCKS (-D)* | Un porto desta máquina é un proxy SOCKS a través do servidor |

*Enderezo de escoita* e *Porto de escoita* son o extremo que agarda conexións, e *Servidor de destino* e *Porto de
destino* a onde se envían. Un reenvío dinámico non ten destino.

## Ligazóns gardadas

*Utilidades > Ligazóns gardadas* lista nunha soa caixa as conexións gardadas de todos os protocolos. *Conectar*
abre a que está baixo o cursor, *Editar* cámbiaa, *Engadir* crea unha nova e *Eliminar* elimínaa. Os cambios
gárdanse cando sae con *Aceptar*.

![A caixa Ligazóns gardadas: cinco conexións por SFTP, FTP, SMB e S3, cada unha co seu nome, protocolo e servidor](shots/saved-links.svg)

*Utilidades > Desconectar*, `Alt+H`, pecha unha conexión; un panel que a mostraba volve ao disco.
