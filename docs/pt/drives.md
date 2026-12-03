# Lugares além do disco

Um painel pode mostrar mais do que os diretórios do seu disco. Onde quer que esteja, os arquivos são visualizados,
editados, copiados e excluídos da mesma maneira.

## Arquivos compactados

`Enter` em um arquivo compactado, como um arquivo zip ou tar, entra nele como se fosse um diretório. Copie arquivos
para fora dele, ou para dentro dele, com `F5`. [Arquivos compactados](archives.md) trata de criar e extrair.

## Servidores, contêineres e dispositivos

*Utilitários > Conexão* abre um painel em outra máquina ou serviço. Cada item guarda uma lista das conexões que
você fez, para conectar de novo; [Conexões](connections.md) descreve a sua caixa.

| Item | O que alcança |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Um servidor por SSH |
| *FTP* | Um servidor FTP ou FTPS |
| *SMB* | Um compartilhamento do Windows |
| *S3* | Um bucket no S3 ou em um serviço compatível |
| *Contêiner Docker*, *Contêiner Podman* | Os arquivos dentro de um contêiner em execução |
| *Dispositivo Android* | Um telefone ou tablet, por `adb` |
| *Remoto do rclone* | Qualquer remoto configurado no `rclone`, como Google Drive ou Dropbox |
| *Conexão GVfs/KIO* | O que o desktop conseguir alcançar, como um telefone por MTP ou um servidor WebDAV |

Um item aparece acinzentado quando o programa de que ele precisa não está instalado; a sua dica de ferramenta diz
o nome do programa.

Você também pode digitar um endereço onde um diretório é pedido, como `sftp://user@host/dir` ou
`smb://host/share`.

*Utilitários > Shell remoto* abre um shell no servidor, no contêiner ou no dispositivo. *Utilitários >
Desconectar*, `Alt+H`, fecha uma conexão; um painel que a estava mostrando volta para o disco.

## Volumes

*Disco > Volumes* lista os discos e as mídias removíveis, e os monta, desmonta e ejeta.

![A janela Volumes: três volumes com o tipo, quanto estão cheios, e o espaço livre e o tamanho](shots/volumes.svg)

### Imagens de disco

`Enter` em uma imagem de disco, um arquivo `.iso` ou `.img`, ou *Disco > Montar imagem* com o cursor sobre uma,
monta-a somente para leitura e a abre no painel. *Disco > Desmontar imagem*, dentro da imagem ou sobre ela, a
desmonta de novo e leva os painéis que estavam dentro dela de volta ao arquivo de imagem. Isso requer o udisks2,
que a maioria dos desktops executa; *ENTER monta imagens de disco* na página
[Painéis de arquivos](settings.md#painéis-de-arquivos) das configurações desativa a parte de `Enter`.

## A Lixeira

![A Lixeira em um painel: um diretório e quatro arquivos que foram excluídos, e de onde veio o que está sob o cursor e quando foi excluído](shots/trash.svg)

`F8` move os arquivos do disco para a Lixeira em vez de excluí-los quando *F8 move para a Lixeira* está marcada na
página [Painéis de arquivos](settings.md#painéis-de-arquivos) das configurações. A caixa
[Excluir](file-operations.md#excluir) tem então *Mover para a Lixeira* marcada; desmarque-a para excluir os arquivos
de vez. [Desfazer](file-operations.md#desfazer), `Ctrl+Z`, desfaz a última movimentação para a Lixeira.

*Disco > Lixeira*, ou um clique duplo no ícone da lixeira, mostra os arquivos da Lixeira no painel ativo. A linha
abaixo do painel diz de onde veio o arquivo sob o cursor e quando foi excluído.

- *Arquivo > Restaurar da Lixeira* devolve os arquivos selecionados ao lugar de onde vieram.
- `F8` ali os exclui de vez.
- `F5` os copia para fora, como de qualquer diretório.

*Disco > Esvaziar Lixeira* exclui de vez tudo o que está na Lixeira, depois de perguntar.

## Favoritos

`Alt+F1` e `Alt+F2` abrem uma lista de diretórios favoritos para o painel esquerdo e o direito, e `Alt+C` para o
ativo. [Favoritos](bookmarks.md) tem as teclas da lista.
