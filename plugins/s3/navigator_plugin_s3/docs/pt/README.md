# Amazon S3

O plugin S3 abre buckets num painel: no Amazon S3, ou em qualquer serviço que fale o seu protocolo, como MinIO, Ceph, Cloudflare R2, Backblaze B2, Wasabi ou DigitalOcean Spaces. Navegue por eles, veja e edite arquivos, e copie arquivos para dentro e para fora com `F5`. Ele precisa do pacote Python `boto3`, que vem com a instalação do plugin.

## Abrir um bucket

`Utilitários > Conexão > S3 (Amazon S3)...` (ou *S3* em *Conexão* na lista de `Alt+F1`/`Alt+F2`) abre um gerenciador de conexões como o dos outros protocolos (a página de ajuda *Conexões*), com estas linhas:

| Linha | O que é |
|---|---|
| *Endpoint* | O endereço do serviço. Uma conexão nova começa com o da Amazon, `s3.amazonaws.com`; um regional como `s3.eu-west-1.amazonaws.com` também funciona. Qualquer outro endereço, como `minio.lan:9000`, é um serviço à parte |
| *Chave de acesso* | Quem você é. Vazia, usa as credenciais da AWS já configuradas (o ambiente, `~/.aws`, o papel de uma instância); o nome de um perfil de `~/.aws` usa esse perfil; qualquer outra coisa é um ID de chave de acesso, e a sua chave secreta é pedida como uma senha |
| *Bucket/pasta* | O bucket, e um diretório dentro dele, onde o painel começa. Vazio, lista os buckets |
| *Criptografar com TLS (HTTPS)* | Marcada, o serviço é acessado por HTTPS (`s3://`); desmarcada, por HTTP simples (`s3+http://`), como costuma ser um MinIO na máquina ao lado |

A chave secreta pode ser guardada no chaveiro da área de trabalho quando é pedida; ela nunca é gravada em nenhum outro lugar.

Da linha de comando: `nav s3://s3.amazonaws.com/bucket/dir` ou `nav s3+http://KEY@minio.lan:9000/bucket`.

## O que é mostrado

A raiz lista os buckets da conta. Uma chave que não pode listá-los ainda pode abrir um bucket pelo nome. Dentro de um bucket, os diretórios são os prefixos dos objetos até uma `/`.

- Um arquivo é enviado inteiro quando é copiado para dentro: um grande sobe em partes à medida que é lido.
- Renomear um arquivo copia-o no servidor e exclui o original. Um diretório é copiado e depois excluído.
- Os objetos não têm permissões, donos ou links a definir, e o seu horário é o de quando foram enviados.

## Quando falha

Um endpoint que não pode ser alcançado fecha a conexão, e o painel volta ao disco. Uma chave secreta errada é pedida de novo. Sem nenhuma credencial, o Navigator diz para informar uma chave de acesso ou configurar uma em `~/.aws`.
