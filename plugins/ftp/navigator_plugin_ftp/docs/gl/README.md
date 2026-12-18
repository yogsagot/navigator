# FTP

O complemento FTP abre nun panel os ficheiros dun servidor FTP ou FTPS: explóreos, visualice e edite ficheiros, e cópieos cara a dentro e cara a fóra con `F5`. Non precisa nada instalado: FTP forma parte de Python.

## Abrir un servidor

`Utilidades > Ligazón > FTP...` (ou *FTP* baixo *Ligazón* na lista de `Alt+F1`/`Alt+F2`) abre un xestor de ligazóns coma o dos outros protocolos (a páxina *Conexións* da Axuda), cunha liña máis:

- *Cifrar con TLS (FTPS)*: marcada, a sesión e os datos van por TLS (`ftps://`); desmarcada, FTP simple
  (`ftp://`). Unha ligazón nova comeza desmarcada.

Un *Usuario* deixado baleiro inicia a sesión como anónimo. O contrasinal pídese cando o servidor o quere, e pódese gardar no anel de claves do escritorio.

Desde a liña de ordes: `nav ftp://user@host/dir` ou `nav ftps://host/`.

## Que funciona

Listar, ver, editar, copiar cara a dentro e cara a fóra, crear directorios, renomear, eliminar e cambiar permisos funcionan como no disco. Un servidor que lista os seus ficheiros con `MLSD` dá as súas horas exactas; o `LIST` dun máis antigo lese o mellor posible. Unha conexión que o servidor corta vólvese establecer.
