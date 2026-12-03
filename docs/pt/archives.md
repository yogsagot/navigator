# Arquivos compactados

O Navigator mostra um arquivo compactado como um diretório: `Enter` num arquivo zip ou tar entra nele, e os arquivos
que ele contém podem ser visualizados e copiados para fora como quaisquer outros. Esta página trata de abrir, criar e
descompactar arquivos compactados.

## Abrir um arquivo compactado

![Um arquivo zip aberto num painel na vista detalhada: seus diretórios e arquivos com tamanho, tamanho compactado, taxa e data, e o tamanho compactado e a taxa do arquivo sob o cursor](shots/open-archive.svg)

`Enter` ou `Ctrl+PgDn` num arquivo compactado entra nele; `..` no topo dele sai de volta. `Enter` reconhece um
arquivo compactado pelo nome: `.zip`, `.tar.gz`, `.7z`, `.deb` e semelhantes. *Arquivo > Compactados > Abrir
compactado*, ou `Ctrl+PgDn`, abre o arquivo sob o cursor como arquivo compactado, seja qual for o nome, que é como
olhar dentro de uma biblioteca estática (`.a`) ou de um AppImage, que `Enter` executaria. Com *ENTER abre compactado*
desmarcado na página [Painéis de arquivos](settings.md#painéis-de-arquivos) das configurações, só `Ctrl+PgDn` faz isso.

Lá dentro, `F5` copia arquivos para fora. Onde o formato pode ser alterado, `F8` exclui arquivos e também é possível
copiar arquivos para dentro. A vista detalhada mostra o tamanho compactado de cada arquivo e o quanto ele foi
compactado.

| Formato | Do que precisa | Pode ser alterado |
|---|---|---|
| ZIP, TAR, e TAR compactado com gzip, bzip2 ou xz | Nada | Sim |
| Um único arquivo compactado com gzip, bzip2, xz ou lzma | Nada | Só esse arquivo |
| TAR ou um único arquivo compactado com zstd | O programa `zstd`, antes do Python 3.14 | Sim; um único arquivo, só esse arquivo |
| 7Z | 7-Zip (`7z`, `7zz` ou `7za`) | Sim |
| RAR | `unrar`, ou o `7z` ou `7zz` do 7-Zip | Só com o `rar` da RARLAB |
| Pacotes Debian e RPM, CPIO, bibliotecas estáticas (`.a`) | Nada | Não |
| Imagens SquashFS e AppImages | `unsquashfs`, do squashfs-tools | Não |

Quando falta um programa, `Enter` diz qual instalar em vez de executar o arquivo. Um arquivo compactado com senha a
pede.

## Testar um arquivo compactado

*Arquivo > Compactados > Testar compactado*, dentro de um arquivo compactado, lê inteiros os arquivos selecionados e
verifica cada um, ou o arquivo compactado inteiro quando o cursor está em `..` e nada está marcado. Um arquivo que
falha na verificação é indicado pelo nome. *Só testar* na caixa [Extrair](#extrair-arquivos) faz o mesmo de fora.

## Criar um arquivo compactado

`Shift+F1`, ou *Arquivo > Compactados > Criar compactado*, compacta a seleção num novo arquivo compactado.

![A caixa Criar arquivo compactado: o nome do arquivo compactado, seu tipo, a compressão e três opções](shots/create-archive.svg)

- *Compactar em* é o nome do arquivo compactado. A linha abre com o diretório do outro painel; um nome sem diretório
  cria o arquivo compactado no diretório atual. *Árvore* escolhe o diretório numa árvore. Se o arquivo compactado já
  existe, você é consultado se deve acrescentar a ele ou substituí-lo.
- *Formato* escolhe o formato. A terminação do nome acompanha o tipo, e digitar uma terminação escolhe o tipo. Um
  tipo que precisa de um programa que você não tem instalado aparece esmaecido, e a linha acima dos botões diz qual.
- *Compressão* troca tempo por tamanho, de *Nenhum* a *Ultra*. Níveis que um formato não tem aparecem esmaecidos; um
  TAR simples não tem nenhum.
- *Senha* criptografa o arquivo compactado. Está disponível para ZIP e 7Z quando o 7-Zip está instalado, e para RAR.
  Você precisa digitá-la uma segunda vez.

Opções:

- *Gravar caminhos* mantém no arquivo compactado os diretórios de cada arquivo, e não só o nome.
- *Mover arquivos* exclui os arquivos depois que estão no arquivo compactado.
- *Seguir links* compacta aquilo para que o link aponta, e não o próprio link.

## Extrair arquivos

![A caixa Extrair arquivos: para onde extrair, Extrair com caminhos marcado, Só testar, e os botões OK, Cancelar, Árvore e Ajuda](shots/extract.svg)

`Shift+F2` num arquivo compactado, ou *Arquivo > Compactados > Extrair compactado*, descompacta-o no diretório que
você indicar. Dentro de um arquivo compactado, *Extrair para* descompacta a seleção.

- *Extrair com caminhos* cria os diretórios do arquivo compactado. Sem isso, todos os arquivos vão direto para o
  diretório de destino.
- *Só testar* verifica erros no arquivo compactado e não grava nada.

*Árvore* escolhe o diretório de destino numa árvore.
