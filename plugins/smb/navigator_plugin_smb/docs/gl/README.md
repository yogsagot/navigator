# SMB (recurso de Windows)

O complemento SMB abre nun panel os ficheiros dun recurso compartido de Windows ou Samba: explóreos, visualice e edite ficheiros, e cópieos cara a dentro e cara a fóra con `F5`. Precisa o paquete de Python `smbprotocol`, que se instala xunto co complemento.

## Abrir un recurso

`Utilidades > Ligazón > SMB (recurso de Windows)...` (ou *SMB* baixo *Ligazón* na lista de `Alt+F1`/`Alt+F2`) abre un xestor de ligazóns coma o dos outros protocolos (a páxina *Conexións* da Axuda). O primeiro nome da liña *Recurso/cartafol* é o recurso, e o que vén despois, un directorio dentro del: `public/docs`. Se se deixa baleira, o panel lista os recursos do servidor.

O contrasinal pídese cando o servidor o quere, e pódese gardar no anel de claves do escritorio. Sen *Usuario*, Navigator conéctase como convidado, ou cun tique de Kerberos que xa teña.

Desde a liña de ordes: `nav smb://user@server/share/dir`.

## Que funciona

Listar, ver, editar, copiar cara a dentro e cara a fóra, crear directorios, renomear e eliminar funcionan como no disco. Os permisos de Windows non se mostran nin se cambian.
