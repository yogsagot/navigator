# Amazon S3

O complemento S3 abre buckets nun panel: en Amazon S3, ou en calquera servizo que fale o seu protocolo, como MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi ou DigitalOcean Spaces. Explóreos, visualice e edite ficheiros, e cópieos cara a dentro e cara a fóra con `F5`. Precisa o paquete de Python `boto3`, que se instala co complemento.

## Abrir un bucket

`Utilidades > Ligazón > S3 (Amazon S3)...` (ou *S3* baixo *Ligazón* na lista de `Alt+F1`/`Alt+F2`) abre un xestor de ligazóns coma o dos outros protocolos (a páxina *Conexións* da Axuda), con estas liñas:

| Liña | Que é |
|---|---|
| *Punto de acceso* | O enderezo do servizo. Unha ligazón nova comeza co de Amazon, `s3.amazonaws.com`; tamén vale un rexional como `s3.eu-west-1.amazonaws.com`. Calquera outro enderezo, como `minio.lan:9000`, é un servizo propio |
| *Clave de acceso* | Quen é vostede. Baleira usa as credenciais de AWS xa configuradas (o ambiente, `~/.aws`, o rol dunha instancia); o nome dun perfil de `~/.aws` usa ese perfil; calquera outra cousa é un ID de clave de acceso, e a súa clave secreta pídese como un contrasinal |
| *Bucket/cartafol* | O bucket, e un directorio dentro del, onde comeza o panel. Baleiro lista os buckets |
| *Cifrar con TLS (HTTPS)* | Marcada, chégase ao servizo por HTTPS (`s3://`); desmarcada, por HTTP simple (`s3+http://`), como adoita ser un MinIO na máquina do lado |

A clave secreta pódese gardar no anel de claves do escritorio cando se pide; nunca se escribe en ningún outro sitio.

Desde a liña de ordes: `nav s3://s3.amazonaws.com/bucket/dir` ou `nav s3+http://KEY@minio.lan:9000/bucket`.

## Que se mostra

A raíz lista os buckets da conta. Unha clave que non pode listalos aínda pode abrir un bucket polo seu nome. Dentro dun bucket, os directorios son os prefixos dos obxectos ata unha `/`.

- Un ficheiro súbese enteiro cando se copia cara a dentro: un grande sobe por partes a medida que se le.
- Renomear un ficheiro cópiao no servidor e elimina o orixinal. Un directorio cópiase e despois elimínase.
- Os obxectos non teñen permisos, propietarios nin ligazóns que establecer, e a súa hora é a da súa subida.

## Cando falla

Un punto de acceso que non se pode alcanzar pecha a conexión, e o panel volve ao disco. Unha clave secreta incorrecta pídese de novo. Sen ningunha credencial, Navigator indica que se dea unha clave de acceso ou que se configure unha en `~/.aws`.
