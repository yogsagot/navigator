# Instantáneas

O complemento de instantáneas mostra versións anteriores dun directorio ou dun ficheiro, a partir das instantáneas que
o seu sistema de ficheiros xa garda:

| Tipo | De onde veñen |
|---|---|
| snapper | Instantáneas Btrfs feitas por snapper (openSUSE, Fedora e outros), coas súas datas e descricións |
| Timeshift | As instantáneas de Timeshift, en modo Btrfs e en modo rsync (tamén noutro disco) |
| ZFS | As instantáneas dun conxunto de datos ZFS |
| `.snapshot` | As instantáneas que ofrece un NetApp ou outro servidor de ficheiros por NFS ou SMB |

Non se cambia nada: as instantáneas só se len, e recuperar algo é unha copia normal.

## Versións anteriores

`Disco > Complementos > Versións anteriores...` lista as instantáneas que conteñen o directorio do panel activo, as máis
novas primeiro, por data, tipo, nome e descrición. Unha instantánea feita antes de que existise o directorio di
*(non existía entón)*. Escolla unha: o panel activo vai ao directorio tal como estaba nesa instantánea, e o outro panel
ao directorio tal como está agora. Para restaurar un ficheiro, cópieo ao outro lado con `F5`.

Cando o panel xa está dentro dunha instantánea, a lista comeza con *Versión actual*, que o leva de volta ao directorio
tal como está agora.

## Comparar con instantánea

`Disco > Complementos > Comparar con instantánea...` pide unha instantánea do mesmo xeito, pon os paneis un xunto ao
outro e abre a xanela *Sincronizar*: cada ficheiro que difire entre a instantánea e o momento actual, ao longo de ambas
as árbores. O seu `F5` copia o lado escollido ao outro, como en `Comparar directorios`.

## Versións dun ficheiro

*Versións deste ficheiro*, no menú do botón dereito dun ficheiro (en *Complementos*), lista a copia dese ficheiro en
cada instantánea que a teña, as máis novas primeiro. Os seus tamaños e datas mostran cales difiren. `F3` mostra unha,
`F5` cópiaa de volta e `..` volve ao directorio.

## Cando non se atopa nada

- O directorio está nun sistema de ficheiros sen instantáneas (ext4, XFS sen instantáneas LVM): non hai nada que
  mostrar.
- As instantáneas pertencen a root. En openSUSE, `/.snapshots` só o pode ler root, e o complemento dío en vez de non
  atopar nada. Execute Navigator como root, ou permita que o seu usuario lea as instantáneas, para velas.
- As instantáneas ZFS lístanse polo nome sen mirar dentro delas, así que unha instantánea feita antes de que existise
  o directorio só se descobre ao abrila.
