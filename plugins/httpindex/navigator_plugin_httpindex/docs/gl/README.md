# Directorios HTTP

O complemento Directorios HTTP abre nun panel a lista de directorios dun servidor web: as páxinas que Apache, nginx, lighttpd, Caddy ou `python -m http.server` fan dun directorio, como o espello dunha distribución, as descargas dun servidor de compilación ou o cartafol compartido dun compañeiro. Os seus ficheiros lístanse como os dun directorio. `F3` visualiza un, `F5` copia ficheiros ao outro panel e `Enter` entra nun directorio.

## Abrir un

- `Utilidades > Ligazón > Directorio HTTP...`, ou *Directorio HTTP...* baixo *Ligazón* na lista de `Alt+F1`/`Alt+F2`:
  escriba o enderezo, como `https://mirror.example.org/pub/`.
- Na liña de ordes ao iniciar: `nav https://mirror.example.org/pub/`.

`Alt+H` (*Desconectar*) péchao, como fai con calquera ligazón.

## Que se mostra

Os nomes saen das ligazóns da páxina: cada ligazón a algo dese directorio é unha entrada, e unha que remata en `/` é un directorio. As ligazóns a outros lugares, as ligazóns de ordenación da páxina e o seu directorio pai quedan fóra. A hora e o tamaño son os que mostra a páxina. Moitos servidores arredondan o tamaño (`12K`), así que os tamaños do panel poden ser aproximados; o tamaño que se usa ao ver ou copiar é o exacto do servidor.

`F3` le un ficheiro grande anaco a anaco cando o servidor o permite, así que un ficheiro grande ábrese de inmediato. Se non, o ficheiro descárgase enteiro primeiro. Non se pode escribir nada: copiar ao panel, eliminar, renomear e crear directorios aparecen desactivados.

## Contrasinais

Un servidor que pide contrasinal precisa un usuario no enderezo: `https://ann@files.example.org/private/`. Navigator pide entón o contrasinal, e *Gardar no anel de claves* gárdao no anel de claves do escritorio. Envíase só a ese servidor, e non se pasa a onde queira que o servidor redirixa.

Prefira enderezos `https://` para todo o que precise contrasinal: por `http://` o contrasinal viaxa sen cifrar.
