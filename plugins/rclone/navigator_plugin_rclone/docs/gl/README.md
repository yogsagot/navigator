# rclone

O complemento rclone abre nun panel calquera remoto que `rclone` coñeza: Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, un servidor WebDAV e uns setenta máis. Explóreos, visualice e edite ficheiros, e cópieos cara a dentro e cara a fóra con `F5`. Precisa a orde `rclone`; sen ela, a súa entrada aparece en gris.

## Abrir un remoto

`Utilidades > Ligazón > Remoto rclone...` (ou *Remoto rclone* baixo *Ligazón* na lista de `Alt+F1`/`Alt+F2`) abre un xestor de ligazóns coma o dos outros protocolos (a páxina *Conexións* da Axuda). Debaixo das súas ligazóns gardadas lista todos os remotos que `rclone config` configurou, co seu tipo; escolla un e prema *Conectar*. `Ctrl+R` le a lista de novo.

- *Remoto* é o nome do remoto, exactamente como o chamou `rclone config`.
- *Directorio* é onde comeza o panel; baleiro é a raíz do remoto.
- *Configurar...* executa `rclone config` nunha xanela, para configurar remotos, cambialos ou eliminalos.

Unha configuración de rclone gardada cifrada pide o seu contrasinal unha vez, e pódese gardar no anel de claves do escritorio.

Desde a liña de ordes: `nav rclone://REMOTE/dir`.

## Que funciona

Listar, ver, editar, copiar cara a dentro e cara a fóra, crear directorios, renomear e eliminar funcionan como no disco, ata onde o servizo o permite: nun remoto que non pode renomear un directorio, este cópiase e elimínase o orixinal.
